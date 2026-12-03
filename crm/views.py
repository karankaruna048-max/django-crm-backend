
from django.utils import timezone
from django.db.models import Count, Q

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from pages.models import Employee

from .models import LeadStatus, Lead, Task, FollowUp

from .serializers import (
    LeadStatusSerializer,
    LeadSerializer,
    TaskSerializer,
    FollowUpSerializer,
    EmployeeSerializer,
)

from .permissions import CRMAccessPermission, has_role


class EmployeeViewSet(viewsets.ModelViewSet):

    queryset = Employee.objects.all()

    serializer_class = EmployeeSerializer

    permission_classes = [
        IsAuthenticated,
        CRMAccessPermission
    ]


class LeadStatusViewSet(viewsets.ModelViewSet):

    queryset = LeadStatus.objects.all()

    serializer_class = LeadStatusSerializer

    permission_classes = [
        IsAuthenticated,
        CRMAccessPermission
    ]


class LeadViewSet(viewsets.ModelViewSet):

    serializer_class = LeadSerializer

    permission_classes = [
        IsAuthenticated,
        CRMAccessPermission
    ]

    # --------------------------------
    # QUERYSET / ROLE-BASED VISIBILITY
    # --------------------------------

    def get_queryset(self):

        user = self.request.user

        queryset = Lead.objects.select_related(
            "status",
            "assigned_to",
            "created_by"
        ).filter(is_active=True)

        # Admin and Manager can access all active leads
        if has_role(user, "Admin", "Manager"):
            return queryset

        # Employee profile
        employee = getattr(user, "employee_profile", None)

        if employee is None:
            return queryset.none()

        # Employee can access assigned or created leads
        return queryset.filter(
            Q(assigned_to=employee) |
            Q(created_by=user)
        ).distinct()

    # --------------------------------
    # CREATE LEAD
    # --------------------------------

    def perform_create(self, serializer):

        serializer.save(
            created_by=self.request.user
        )

    # --------------------------------
    # PIPELINE
    # --------------------------------

    @action(detail=False, methods=["get"])
    def pipeline(self, request):

        # Only count leads accessible to current user
        visible_leads = self.get_queryset()

        # Active pipeline statuses
        statuses = LeadStatus.objects.filter(
            is_active=True
        ).order_by("sort_order")

        result = []

        for pipeline_status in statuses:

            total = visible_leads.filter(
                status=pipeline_status
            ).count()

            result.append({
                "id": pipeline_status.id,
                "name": pipeline_status.name,
                "sort_order": pipeline_status.sort_order,
                "total_leads": total,
            })

        return Response(result)

    # --------------------------------
    # CHANGE LEAD STATUS
    # --------------------------------

    @action(detail=True, methods=["post"])
    def change_status(self, request, pk=None):

        lead = self.get_object()

        new_status_id = request.data.get("status")

        if not new_status_id:

            return Response(
                {"error": "Status is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:

            new_status = LeadStatus.objects.get(
                id=new_status_id,
                is_active=True
            )

        except LeadStatus.DoesNotExist:

            return Response(
                {"error": "Invalid lead status."},
                status=status.HTTP_400_BAD_REQUEST
            )

        lead.status = new_status

        lead.save(
            update_fields=["status", "updated_at"]
        )

        return Response(
            LeadSerializer(lead).data
        )

    # --------------------------------
    # FILTERING
    # --------------------------------

    filterset_fields = {
        "status": ["exact"],
        "source": ["exact"],
        "assigned_to": ["exact"],
        "is_active": ["exact"],
        "created_at": [
            "date",
            "date__gte",
            "date__lte"
        ],
    }

    # --------------------------------
    # SEARCHING
    # --------------------------------

    search_fields = [
        "company_name",
        "contact_name",
        "email",
        "phone",
    ]

    # --------------------------------
    # ORDERING
    # --------------------------------

    ordering_fields = [
        "created_at",
        "estimated_value",
        "expected_close_date",
    ]

    ordering = ["-created_at"]


class TaskViewSet(viewsets.ModelViewSet):

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated,
        CRMAccessPermission
    ]

    def get_queryset(self):

        user = self.request.user

        queryset = Task.objects.select_related(
            "lead", "assigned_to", "assigned_by"
        )

        if has_role(user, "Admin", "Manager"):
            return queryset

        employee = getattr(user, "employee_profile", None)

        if employee is None:
            return queryset.none()

        return queryset.filter(
            Q(assigned_to=employee) |
            Q(lead__assigned_to=employee)
        ).distinct()

    def perform_create(self, serializer):

        serializer.save(assigned_by=self.request.user)

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):

        task = self.get_object()

        task.status = "completed"
        task.completed_at = timezone.now()

        task.save(
            update_fields=["status", "completed_at"]
        )

        return Response(
            TaskSerializer(task).data
        )

    filterset_fields = [
    "status",
    "priority",
    "assigned_to",
    "lead",
    ]

    search_fields = [
    "title",
    "description",
    "lead__company_name",
    ]

    ordering_fields = [
    "due_date",
    "created_at",
    ]

class FollowUpViewSet(viewsets.ModelViewSet):

    serializer_class = FollowUpSerializer

    permission_classes = [
        IsAuthenticated,
        CRMAccessPermission
    ]

    def get_queryset(self):

        user = self.request.user

        queryset = FollowUp.objects.select_related(
            "lead", "assigned_to", "created_by"
        )

        if has_role(user, "Admin", "Manager"):
            return queryset

        employee = getattr(user, "employee_profile", None)

        if employee is None:
            return queryset.none()

        return queryset.filter(
            Q(assigned_to=employee) |
            Q(lead__assigned_to=employee)
        ).distinct()

    def perform_create(self, serializer):

        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):

        followup = self.get_object()

        followup.completed_at = timezone.now()

        followup.save(update_fields=["completed_at"])

        return Response(
            FollowUpSerializer(followup).data
        )

    filterset_fields = [
    "followup_type",
    "assigned_to",
    "lead",
    ]

    search_fields = [
    "notes",
    "lead__company_name",
    ]

    ordering_fields = [
    "scheduled_at",
    "created_at",
    ]
