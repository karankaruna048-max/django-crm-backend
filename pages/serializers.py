from rest_framework import serializers
from pages.models import Employee, Department


class EmployeeSerializer(serializers.ModelSerializer):

    department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        required = False,
        allow_null = True
    )

    class Meta:
        model = Employee

        fields = [
            "id",
            "name",
            "email",
            "designation",
            "department",
            "salary"
        ]