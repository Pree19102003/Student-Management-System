"""
URL Routing for students app.
Exposes REST endpoints using DRF DefaultRouter and dedicated APIViews.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, HealthCheckView, DashboardStatsView

# Create DRF router and register the StudentViewSet
router = DefaultRouter()
router.register(r"students", StudentViewSet, basename="student")

urlpatterns = [
    # Health check endpoint: GET /api/health/
    path("health/", HealthCheckView.as_view(), name="api-health"),
    # Dashboard summary metrics: GET /api/dashboard/stats/
    path("dashboard/stats/", DashboardStatsView.as_view(), name="dashboard-stats"),
    # Student CRUD endpoints: /api/students/ and /api/students/{id}/
    path("", include(router.urls)),
]
