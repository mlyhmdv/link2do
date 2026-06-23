from rest_framework import serializers

from .models import NotificationPreferences


class NotificationPreferencesSerializer(serializers.ModelSerializer):
    class Meta:
        model = NotificationPreferences
        fields = (
            'one_week_before',
            'three_days_before',
            'one_day_before',
            'one_hour_before',
        )
