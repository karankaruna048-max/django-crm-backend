from rest_framework import serializers

from crm.models import FollowUp , Lead , LeadStatus , Task

from pages.models import Employee

from django.contrib.auth.models import User


class LeadStatusSerializer(serializers.ModelSerializer):

    class Meta:

        model = LeadStatus

        fields = "__all__"

class LeadSerializer(serializers.ModelSerializer):

    status_name = serializers.CharField(
        source="status.name",
        read_only=True
    )

    assigned_employee_name = serializers.CharField(
        source="assigned_to.name",
        read_only=True
    )

    #this field never need drf automatically creates it , but you need this for read_only behaviour...
    created_by = serializers.PrimaryKeyRelatedField(
        read_only=True
    )

    class Meta:
        model = Lead

        fields = "__all__"

        read_only_fields = (
            "created_by",
            "created_at",
            "updated_at",
        )

    def validate_estimated_value(self, value):

        if value < 0:
            raise serializers.ValidationError(
                "Estimated value cannot be negative."
            )

        return value


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = "__all__"

        read_only_fields = (
            "assigned_by",
            "created_at",
            "updated_at",
        )

    # Add this method inside TaskSerializer
    def validate_lead(self, lead):

        request = self.context.get("request")

        if request is None:
            return lead

        user = request.user

        if user.is_superuser or user.groups.filter(
            name__in=["Admin", "Manager"]
        ).exists():
            return lead

        employee = getattr(user, "employee_profile", None)

        if employee is None:
            raise serializers.ValidationError(
                "Employee profile not found."
            )

        if lead.assigned_to_id != employee.id:
            raise serializers.ValidationError(
                "You cannot create tasks for this lead."
            )

        return lead
    

class FollowUpSerializer(serializers.ModelSerializer):

    class Meta:
        model = FollowUp
        fields = "__all__"

        read_only_fields = (
            "created_by",
            "created_at",
            "completed_at",
        )

class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Employee
        fields = "__all__"









class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "password",
        ]

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"],
        )

        return user