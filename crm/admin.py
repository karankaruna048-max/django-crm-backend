from django.contrib import admin

from .models import (
    LeadStatus,
    Lead,
    Task,
    FollowUp
)


@admin.register(LeadStatus)
class LeadStatusAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'sort_order',
        'is_won',
        'is_lost',
        'is_active'
    )

    list_filter = ('is_active', 'is_won', 'is_lost')

    search_fields = ('name',)


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):

    list_display = (
        'company_name',
        'contact_name',
        'status',
        'assigned_to',
        'estimated_value',
        'created_at'
    )

    list_filter = (
        'status',
        'source',
        'is_active'
    )

    search_fields = (
        'company_name',
        'contact_name',
        'email',
        'phone'
    )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'lead',
        'assigned_to',
        'priority',
        'status',
        'due_date'
    )

    list_filter = ('priority', 'status')

    search_fields = ('title', 'lead__company_name')


@admin.register(FollowUp)
class FollowUpAdmin(admin.ModelAdmin):

    list_display = (
        'lead',
        'assigned_to',
        'followup_type',
        'followup_date'
    )

    list_filter = ('followup_type',)

    search_fields = ('lead__company_name', 'notes')