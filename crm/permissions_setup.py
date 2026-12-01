from django.contrib.auth.models import Group , Permission
from django.contrib.contenttypes.models import ContentType

from crm.models import Task, Lead , FollowUp


def create_crm_groups():

    sales_group, _ = Group.objects.get_or_create(
        name="Sales Executive"
    )

    manager_group, _ = Group.objects.get_or_create(
        name="Manager"
    )

    lead_type = ContentType.objects.get_for_model(Lead)
    task_type = ContentType.objects.get_for_model(Task)
    followup_type = ContentType.objects.get_for_model(FollowUp)

    sales_permissions = Permission.objects.filter(
        content_type__in = [
            lead_type,
            task_type,
            followup_type
        ],

        codename__in =[
            'view_lead',
            'add_lead',
            'change_lead',
            'view_task',
            'add_task',
            'change_task',
            'view_followup',
            'add_followup',
        ]
    )

    sales_group.permissions.set(sales_permissions)

    manager_permissions = Permission.objects.filter(
        content_type__in = [
            lead_type,
            task_type,
            followup_type
        ],
    )

    manager_group.permissions.set(manager_permissions)