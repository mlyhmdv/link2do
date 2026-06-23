from django.contrib import admin

from .models import NotificationPreferences


@admin.register(NotificationPreferences)
class NotificationPreferencesAdmin(admin.ModelAdmin):
    list_display = ('user', 'one_week_before', 'three_days_before', 'one_day_before', 'one_hour_before')
