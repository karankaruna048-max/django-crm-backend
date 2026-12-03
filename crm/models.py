from django.db import models
from django.conf import settings

# Create your models here.

class LeadStatus(models.Model):

    name = models.CharField(
        max_length=50,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    sort_order = models.PositiveIntegerField(
        default=0
    )

    is_won= models.BooleanField(
        default=False
    )

    is_lost = models.BooleanField(
        default=False
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now= True
    )

    class meta:

        ordering = ['sort_order','id']

    def __str__(self):
        return self.name





class Lead(models.Model):

    class Source(models.TextChoices):
        WEBSITE = 'website', 'Website'
        REFERRAL = 'referral', 'Referral'
        SOCIAL_MEDIA = 'social_media', 'Social Media'
        COLD_CALL = 'cold_call', 'Cold Call'
        OTHER = 'other', 'Other'

    company_name = models.CharField(
        max_length=200
    )

    contact_name = models.CharField(
        max_length=150
    )

    email = models.EmailField(
        blank=True
    )

    phone = models.CharField(
        max_length=20
    )

    source = models.CharField(
        max_length=20,
        choices=Source.choices,
        default=Source.OTHER
    )

    status = models.ForeignKey(
        LeadStatus,
        on_delete=models.PROTECT,
        related_name='leads'
    )

    assigned_to = models.ForeignKey(
        'pages.Employee',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_leads'
    )


    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_leads'
    )

    estimated_value = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    expected_close_date = models.DateField(
        null=True,
        blank=True
    )

    notes = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-created_at']

        indexes = [
            models.Index(
                fields=['status', 'assigned_to']
            ),
            models.Index(
                fields=['created_at']
            ),
        ]

    def __str__(self):
        return self.company_name



class Task(models.Model):

    class Priority(models.TextChoices):
        LOW = 'low', 'Low'
        MEDIUM = 'medium', 'Medium'
        HIGH = 'high', 'High'
        URGENT = 'urgent', 'Urgent'

    class Status(models.TextChoices):
        TODO = 'todo', 'To Do'
        IN_PROGRESS = 'in_progress', 'In Progress'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True
    )

    lead = models.ForeignKey(
        Lead,
        on_delete=models.CASCADE,
        related_name='tasks'
    )

    assigned_to = models.ForeignKey(
        'pages.Employee',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='crm_tasks'
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_crm_tasks'
    )

    priority = models.CharField(
        max_length=10,
        choices=Priority.choices,
        default=Priority.MEDIUM
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.TODO
    )

    due_date = models.DateTimeField(
        null=True,
        blank=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['due_date', '-created_at']

        indexes = [
            models.Index(
                fields=['assigned_to', 'status']
            ),
            models.Index(
                fields=['due_date']
            ),
        ]

    def __str__(self):
        return self.title



class FollowUp(models.Model):

    class FollowUpType(models.TextChoices):
        CALL = 'call', 'Phone Call'
        EMAIL = 'email', 'Email'
        MEETING = 'meeting', 'Meeting'
        WHATSAPP = 'whatsapp', 'WhatsApp'
        OTHER = 'other', 'Other'

    lead = models.ForeignKey(
        Lead,
        on_delete=models.CASCADE,
        related_name='followups'
    )

    assigned_to = models.ForeignKey(
        'pages.Employee',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='crm_followups'
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_crm_followups'
    )

    followup_type = models.CharField(
        max_length=20,
        choices=FollowUpType.choices,
        default=FollowUpType.CALL
    )

    notes = models.TextField()

    followup_date = models.DateTimeField()

    next_followup_date = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-followup_date']

        indexes = [
            models.Index(
                fields=['lead', 'followup_date']
            )
        ]

    def __str__(self):
        return f"{self.lead.company_name} - {self.followup_type}"