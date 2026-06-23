from rest_framework import generics

from .models import NotificationPreferences
from .serializers import NotificationPreferencesSerializer


class NotificationPreferencesView(generics.RetrieveUpdateAPIView):
    serializer_class = NotificationPreferencesSerializer

    def get_object(self):
        prefs, _ = NotificationPreferences.objects.get_or_create(user=self.request.user)
        return prefs
