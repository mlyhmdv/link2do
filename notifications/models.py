from django.conf import settings
from django.db import models


class NotificationPreferences(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notification_preferences',
    )
    one_week_before = models.BooleanField(default=True)
    three_days_before = models.BooleanField(default=True)
    one_day_before = models.BooleanField(default=True)
    one_hour_before = models.BooleanField(default=False)

    def __str__(self):
        return f'Notification prefs for {self.user.email}'
