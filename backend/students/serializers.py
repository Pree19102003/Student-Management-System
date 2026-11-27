"""
Serializers for Student Model.
Translates between Student model instances and JSON representations.
Handles data validation for create and update operations.
"""

from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    """
    Serializer for Student model.
    Converts database records to JSON and validates incoming client payloads.
    """

    class Meta:
        model = Student
        fields = [
            "id",
            "student_id",
            "full_name",
            "email",
            "phone_number",
            "department",
            "year_of_study",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_full_name(self, value):
        """Ensure full name has meaningful content and is not just whitespace."""
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise serializers.ValidationError(
                "Full name must be at least 2 characters long."
            )
        return cleaned

    def validate_student_id(self, value):
        """
        Validate student_id:
        - Strip whitespace
        - Ensure uppercase convention for consistency
        - Ensure minimum length
        """
        cleaned = value.strip().upper()
        if len(cleaned) < 3:
            raise serializers.ValidationError(
                "Student ID must be at least 3 characters long."
            )
        return cleaned

    def validate_email(self, value):
        """Normalize email address to lowercase."""
        return value.strip().lower()

    def validate_year_of_study(self, value):
        """Ensure year of study is within valid academic bounds (1 to 4)."""
        if value not in [1, 2, 3, 4]:
            raise serializers.ValidationError(
                "Year of study must be between 1 and 4."
            )
        return value
