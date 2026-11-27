"""
Student Model Definition.
Defines the database schema managed by Django ORM and applied via migrations.
"""

from django.db import models


class Student(models.Model):
    """
    Represents a student enrolled in the institution.

    Fields:
        student_id: Unique institutional identifier (e.g., STU-2024-001)
        full_name: The student's legal or official name
        email: Unique institutional or personal contact email
        phone_number: Contact telephone number
        department: Academic program/department
        year_of_study: Current year level (1 = First Year, 4 = Final Year)
        created_at: Automatic timestamp when record was inserted
        updated_at: Automatic timestamp when record was last modified
    """

    DEPARTMENT_CHOICES = [
        ("Computer Science", "Computer Science"),
        ("Information Technology", "Information Technology"),
        ("Software Engineering", "Software Engineering"),
        ("Data Science", "Data Science"),
        ("Electrical Engineering", "Electrical Engineering"),
        ("Mechanical Engineering", "Mechanical Engineering"),
        ("Business Administration", "Business Administration"),
    ]

    YEAR_CHOICES = [
        (1, "Year 1 (Freshman)"),
        (2, "Year 2 (Sophomore)"),
        (3, "Year 3 (Junior)"),
        (4, "Year 4 (Senior)"),
    ]

    student_id = models.CharField(
        max_length=20,
        unique=True,
        help_text="Unique institutional student ID (e.g. STU-1001)",
    )
    full_name = models.CharField(
        max_length=120,
        help_text="Student's full official name",
    )
    email = models.EmailField(
        unique=True,
        help_text="Student's unique email address",
    )
    phone_number = models.CharField(
        max_length=25,
        blank=True,
        default="",
        help_text="Contact phone number (optional)",
    )
    department = models.CharField(
        max_length=60,
        choices=DEPARTMENT_CHOICES,
        default="Computer Science",
        help_text="Academic department/major",
    )
    year_of_study = models.PositiveSmallIntegerField(
        choices=YEAR_CHOICES,
        default=1,
        help_text="Current academic year level (1 to 4)",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Timestamp when the student was registered",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Timestamp when the student record was last updated",
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Student"
        verbose_name_plural = "Students"

    def __str__(self):
        return f"{self.full_name} ({self.student_id}) - {self.department}"
