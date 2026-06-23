from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Opportunity(models.Model):
    CATEGORY_CHOICES = [
        ('Job', 'Job'),
        ('Education', 'Education'),
        ('Innovation', 'Innovation'),
        ('Misc', 'Misc'),
    ]
    URGENCY_CHOICES = [
        ('Critical', 'Critical'),
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]
    STATUS_CHOICES = [
        ('not_started', 'Not started'),
        ('in_progress', 'In progress'),
        ('done', 'Done'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='opportunities')
    name = models.CharField(max_length=500)
    company = models.CharField(max_length=255, blank=True)
    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES, default='Job')
    sub_category = models.CharField(max_length=128, blank=True)
    source_url = models.URLField(blank=True)
    deadline = models.DateField(null=True, blank=True)
    urgency = models.CharField(max_length=16, choices=URGENCY_CHOICES, default='Medium')
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='not_started')
    notes = models.TextField(blank=True)
    time_slot = models.CharField(max_length=64, blank=True)
    time_left_label = models.CharField(max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Integration(models.Model):
    PROVIDER_CHOICES = [
        ('google_calendar', 'Google Calendar'),
        ('apple_calendar', 'Apple Calendar'),
        ('outlook', 'Outlook'),
        ('notion', 'Notion'),
        ('todoist', 'Todoist'),
        ('trello', 'Trello'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='integrations')
    provider = models.CharField(max_length=32, choices=PROVIDER_CHOICES)
    connected = models.BooleanField(default=False)
    access_token = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'provider')

    def __str__(self):
        return f'{self.user.email} - {self.provider}'
