"""
Automated Test Suite for Student Management System API.
Uses Django REST Framework's APITestCase.
Runs tests against a temporary test database (does NOT affect production or Supabase).
"""

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Student


class StudentAPITests(APITestCase):
    """Test suite covering health check, CRUD operations, validation, and dashboard metrics."""

    def setUp(self):
        """Create sample initial data for test cases."""
        self.student1 = Student.objects.create(
            student_id="STU-1001",
            full_name="Alice Johnson",
            email="alice@example.com",
            phone_number="+1-555-0101",
            department="Computer Science",
            year_of_study=3,
        )
        self.student2 = Student.objects.create(
            student_id="STU-1002",
            full_name="Bob Smith",
            email="bob@example.com",
            phone_number="+1-555-0102",
            department="Electrical Engineering",
            year_of_study=2,
        )

    # 1. Health Check Test
    def test_health_check_endpoint(self):
        """Verify GET /api/health/ returns HTTP 200 and reports database is healthy."""
        url = reverse("api-health")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data.get("status"), "ok")
        self.assertEqual(response.data.get("database"), "healthy")

    # 2. Student Creation Test
    def test_create_valid_student(self):
        """Verify creating a valid student returns HTTP 201 and stores data in DB."""
        url = reverse("student-list")
        payload = {
            "student_id": "STU-1003",
            "full_name": "Charlie Brown",
            "email": "charlie@example.com",
            "phone_number": "+1-555-0103",
            "department": "Software Engineering",
            "year_of_study": 1,
        }
        response = self.client.post(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["student_id"], "STU-1003")
        self.assertEqual(response.data["full_name"], "Charlie Brown")
        self.assertTrue(Student.objects.filter(student_id="STU-1003").exists())

    # 3. Invalid Input / Validation Tests
    def test_create_student_duplicate_id_fails(self):
        """Verify creating a student with an existing student_id returns HTTP 400."""
        url = reverse("student-list")
        payload = {
            "student_id": "STU-1001",  # Already exists from setUp
            "full_name": "Duplicate Student",
            "email": "unique@example.com",
            "department": "Computer Science",
            "year_of_study": 1,
        }
        response = self.client.post(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("student_id", response.data)

    def test_create_student_invalid_email_fails(self):
        """Verify creating a student with a malformed email returns HTTP 400."""
        url = reverse("student-list")
        payload = {
            "student_id": "STU-9999",
            "full_name": "Bad Email",
            "email": "not-an-email",
            "department": "Computer Science",
            "year_of_study": 1,
        }
        response = self.client.post(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.data)

    def test_create_student_invalid_year_fails(self):
        """Verify creating a student with year_of_study outside 1-4 returns HTTP 400."""
        url = reverse("student-list")
        payload = {
            "student_id": "STU-9998",
            "full_name": "Invalid Year",
            "email": "invalityear@example.com",
            "department": "Computer Science",
            "year_of_study": 5,  # Exceeds max 4
        }
        response = self.client.post(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("year_of_study", response.data)

    # 4. Student Listing Test
    def test_list_students(self):
        """Verify GET /api/students/ returns list containing all students."""
        url = reverse("student-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    # 5. Student Search Filtering Test
    def test_search_students_by_name(self):
        """Verify ?search= query returns matching students."""
        url = f"{reverse('student-list')}?search=Alice"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["full_name"], "Alice Johnson")

    def test_search_students_by_student_id(self):
        """Verify ?search= query matches student ID."""
        url = f"{reverse('student-list')}?search=1002"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["student_id"], "STU-1002")

    # 6. Student Detail Test
    def test_retrieve_single_student(self):
        """Verify GET /api/students/{id}/ returns full student details."""
        url = reverse("student-detail", kwargs={"pk": self.student1.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["student_id"], "STU-1001")
        self.assertEqual(response.data["email"], "alice@example.com")

    # 7. Student Update Test (PUT and PATCH)
    def test_update_student_put(self):
        """Verify PUT /api/students/{id}/ updates all student fields."""
        url = reverse("student-detail", kwargs={"pk": self.student1.id})
        payload = {
            "student_id": "STU-1001",
            "full_name": "Alice J. Miller",
            "email": "alice.miller@example.com",
            "phone_number": "+1-555-9999",
            "department": "Data Science",
            "year_of_study": 4,
        }
        response = self.client.put(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["full_name"], "Alice J. Miller")
        self.assertEqual(response.data["department"], "Data Science")
        self.assertEqual(response.data["year_of_study"], 4)

    def test_partial_update_student_patch(self):
        """Verify PATCH /api/students/{id}/ updates specified field only."""
        url = reverse("student-detail", kwargs={"pk": self.student2.id})
        payload = {"phone_number": "+1-555-8888"}
        response = self.client.patch(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["phone_number"], "+1-555-8888")
        # Ensure other fields remained unchanged
        self.student2.refresh_from_db()
        self.assertEqual(self.student2.phone_number, "+1-555-8888")
        self.assertEqual(self.student2.full_name, "Bob Smith")

    # 8. Student Deletion Test
    def test_delete_student(self):
        """Verify DELETE /api/students/{id}/ removes student record from database."""
        url = reverse("student-detail", kwargs={"pk": self.student1.id})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Student.objects.filter(id=self.student1.id).exists())

    # 9. Dashboard Statistics Test
    def test_dashboard_stats_endpoint(self):
        """Verify GET /api/dashboard/stats/ returns aggregated calculations."""
        url = reverse("dashboard-stats")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["total_students"], 2)
        self.assertIn("departments", response.data)
        self.assertIn("year_distribution", response.data)
        self.assertIn("recent_students", response.data)
        self.assertEqual(len(response.data["recent_students"]), 2)
