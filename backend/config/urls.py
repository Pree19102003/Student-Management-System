"""
Root URL Configuration for Student Management System.
Routes API requests to the students app and provides a root index endpoint.
"""

from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse


def root_api_index(request):
    """Simple JSON welcome message at the backend root for quick verification."""
    return JsonResponse(
        {
            "name": "Student Management System API",
            "version": "1.0.0",
            "status": "online",
            "endpoints": {
                "health": "/api/health/",
                "students": "/api/students/",
                "dashboard_stats": "/api/dashboard/stats/",
                "admin": "/admin/",
            },
            "documentation": "See DEPLOYMENT_GUIDE.md and LOCAL_SETUP_GUIDE.md in project root.",
        }
    )


urlpatterns = [
    path("", root_api_index, name="api-root-index"),
    path("admin/", admin.site.urls),
    path("api/", include("students.urls")),
]
