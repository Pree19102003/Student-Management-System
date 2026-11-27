"""
Django Admin Configuration for Student Model.
Provides an administrative UI for viewing and managing student records.
"""

from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "student_id",
        "full_name",
        "email",
        "department",
        "year_of_study",
        "created_at",
    )
    list_filter = ("department", "year_of_study", "created_at")
    search_fields = ("student_id", "full_name", "email", "phone_number")
    ordering = ("-created_at",)
    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        (
            "Student Identification",
            {
                "fields": ("student_id", "full_name"),
            },
        ),
        (
            "Contact Information",
            {
                "fields": ("email", "phone_number"),
            },
        ),
        (
            "Academic Program",
            {
                "fields": ("department", "year_of_study"),
            },
        ),
        (
            "Audit Timestamps",
            {
                "fields": ("created_at", "updated_at"),
                "classes": ("collapse",),
            },
        ),
    )
