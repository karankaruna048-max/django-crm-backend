
from rest_framework.permissions import BasePermission, SAFE_METHODS


def has_role(user, *roles):

    if user.is_superuser:
        return True

    return user.groups.filter(name__in=roles).exists()


class CRMAccessPermission(BasePermission):

    def has_permission(self, request, view):

        if not request.user or not request.user.is_authenticated:
            return False

        # Everyone authenticated can perform safe requests.
        if request.method in SAFE_METHODS:
            return True

        # Admin and Manager can manage employees and pipeline.
        if view.basename in ["employees", "lead-status"]:
            return has_role(request.user, "Admin", "Manager")

        # Admin, Manager and Sales can create CRM records.
        if view.basename in ["leads", "tasks", "followups"]:
            return has_role(
                request.user, "Admin", "Manager", "Sales"
            )

        return False

    def has_object_permission(self, request, view, obj):

        user = request.user

        if has_role(user, "Admin", "Manager"):
            return True

        # Sales employees may only access their own assignments.
        employee = getattr(user, "employee_profile", None)

        if employee is None:
            return False

        if isinstance(obj, Lead):
            return (
                obj.assigned_to_id == employee.id
                or obj.created_by_id == user.id
            )

        if isinstance(obj, Task):
            return (
                obj.assigned_to_id == employee.id
                or obj.lead.assigned_to_id == employee.id
            )

        if isinstance(obj, FollowUp):
            return (
                obj.assigned_to_id == employee.id
                or obj.lead.assigned_to_id == employee.id
            )

        return False


from .models import Lead, Task, FollowUp
