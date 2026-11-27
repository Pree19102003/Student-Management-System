"""
API Views for Student Management System.
Includes:
- HealthCheckView: Verifies backend and database connectivity.
- StudentViewSet: Full CRUD operations, search, and department filtering.
- DashboardStatsView: Aggregates student statistics for the dashboard.
"""

import logging
from django.utils import timezone
from django.db import connection
from django.db.models import Count, Q
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Student
from .serializers import StudentSerializer

# Application-level logger configured in settings.py
logger = logging.getLogger("students")


class HealthCheckView(APIView):
    """
    Health check endpoint to verify backend server readiness and database status.
    Endpoint: GET /api/health/
    """

    def get(self, request):
        db_status = "healthy"
        db_engine = connection.settings_dict.get("ENGINE", "unknown").split(".")[-1]

        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1;")
                cursor.fetchone()
        except Exception as e:
            db_status = f"unhealthy: {str(e)}"
            logger.error(f"[HEALTH CHECK] Database connection failed: {e}")
            return Response(
                {
                    "status": "error",
                    "database": db_status,
                    "engine": db_engine,
                    "timestamp": timezone.now().isoformat(),
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        return Response(
            {
                "status": "ok",
                "service": "student-management-backend",
                "database": db_status,
                "engine": db_engine,
                "timestamp": timezone.now().isoformat(),
            },
            status=status.HTTP_200_OK,
        )


class StudentViewSet(viewsets.ModelViewSet):
    """
    ViewSet providing standard CRUD operations, search, and filtering for Students.
    Endpoints:
    - GET    /api/students/          -> List students (supports ?search= and ?department=)
    - POST   /api/students/          -> Create a new student
    - GET    /api/students/{id}/     -> Retrieve single student details
    - PUT    /api/students/{id}/     -> Update student completely
    - PATCH  /api/students/{id}/     -> Update student partially
    - DELETE /api/students/{id}/     -> Remove student record
    """

    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get_queryset(self):
        """
        Optionally filter the returned students queryset by search query or department.
        Search checks against full_name, student_id, and email.
        """
        queryset = Student.objects.all()
        search_query = self.request.query_params.get("search", "").strip()
        department_filter = self.request.query_params.get("department", "").strip()

        if search_query:
            queryset = queryset.filter(
                Q(full_name__icontains=search_query)
                | Q(student_id__icontains=search_query)
                | Q(email__icontains=search_query)
            )

        if department_filter:
            queryset = queryset.filter(department__iexact=department_filter)

        return queryset

    def perform_create(self, serializer):
        """Save a new student record and log the event for classroom monitoring."""
        student = serializer.save()
        logger.info(
            f"[STUDENT CREATED] ID: {student.id} | Student ID: {student.student_id} | "
            f"Name: '{student.full_name}' | Dept: '{student.department}'"
        )

    def perform_update(self, serializer):
        """Update an existing student record and log the event."""
        student = serializer.save()
        logger.info(
            f"[STUDENT UPDATED] ID: {student.id} | Student ID: {student.student_id} | "
            f"Name: '{student.full_name}' | Dept: '{student.department}'"
        )

    def perform_destroy(self, instance):
        """Delete a student record and log the event."""
        student_id = instance.student_id
        student_name = instance.full_name
        pk = instance.id
        instance.delete()
        logger.info(
            f"[STUDENT DELETED] ID: {pk} | Student ID: {student_id} | Name: '{student_name}'"
        )

    def create(self, request, *args, **kwargs):
        """Intercept creation to log validation errors if submitted data is invalid."""
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            logger.warning(
                f"[VALIDATION FAILED] POST /api/students/ | Errors: {serializer.errors}"
            )
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            serializer.data, status=status.HTTP_201_CREATED, headers=headers
        )

    def update(self, request, *args, **kwargs):
        """Intercept update to log validation errors if submitted data is invalid."""
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if not serializer.is_valid():
            logger.warning(
                f"[VALIDATION FAILED] PUT/PATCH /api/students/{instance.id}/ | Errors: {serializer.errors}"
            )
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        self.perform_update(serializer)
        return Response(serializer.data)


class DashboardStatsView(APIView):
    """
    Endpoint providing aggregated statistics for the frontend dashboard.
    Endpoint: GET /api/dashboard/stats/
    """

    def get(self, request):
        total_students = Student.objects.count()

        # Department distribution aggregation
        dept_counts = (
            Student.objects.values("department")
            .annotate(count=Count("id"))
            .order_by("-count")
        )

        # Year of study distribution
        year_counts = (
            Student.objects.values("year_of_study")
            .annotate(count=Count("id"))
            .order_by("year_of_study")
        )

        # 5 most recent registrations
        recent_students = Student.objects.all()[:5]
        recent_serializer = StudentSerializer(recent_students, many=True)

        return Response(
            {
                "total_students": total_students,
                "departments": list(dept_counts),
                "year_distribution": list(year_counts),
                "recent_students": recent_serializer.data,
                "timestamp": timezone.now().isoformat(),
            },
            status=status.HTTP_200_OK,
        )
