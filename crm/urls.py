
from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .auth_views import RegisterAPIView

from .views import (
    EmployeeViewSet,
    LeadStatusViewSet,
    LeadViewSet,
    TaskViewSet,
    FollowUpViewSet,
)


router = DefaultRouter()

router.register(
    "employees",
    EmployeeViewSet,
    basename="employees"
)

router.register(
    "lead-status",
    LeadStatusViewSet,
    basename="lead-status"
)

router.register(
    "leads",
    LeadViewSet,
    basename="leads"
)

router.register(
    "tasks",
    TaskViewSet,
    basename="tasks"
)

router.register(
    "followups",
    FollowUpViewSet,
    basename="followups"
)



urlpatterns = [

    path(
    "auth/register/",
    RegisterAPIView.as_view(),
    name="crm_register"
),

    path("", include(router.urls)),

]
