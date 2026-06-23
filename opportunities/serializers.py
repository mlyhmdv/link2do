from datetime import date

from django.conf import settings
from rest_framework import serializers

from .models import Opportunity


class OpportunitySerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    deadline = serializers.DateField(required=False, allow_null=True)
    timeLeftLabel = serializers.CharField(source='time_left_label', required=False, allow_blank=True)
    subCategory = serializers.CharField(source='sub_category', required=False, allow_blank=True)
    timeSlot = serializers.CharField(source='time_slot', required=False, allow_blank=True)
    sourceUrl = serializers.URLField(source='source_url', required=False, allow_blank=True)

    class Meta:
        model = Opportunity
        fields = (
            'id',
            'name',
            'company',
            'category',
            'subCategory',
            'sourceUrl',
            'deadline',
            'timeLeftLabel',
            'urgency',
            'status',
            'notes',
            'timeSlot',
            'created_at',
            'updated_at',
        )
        read_only_fields = ('id', 'created_at', 'updated_at')

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['id'] = str(instance.pk)
        if instance.deadline:
            data['deadline'] = instance.deadline.isoformat()
        status_map = {
            'not_started': 'START',
            'in_progress': 'IN REVIEW',
            'done': 'COMPLETED',
        }
        data['status'] = status_map.get(instance.status, instance.status)
        return data

    def to_internal_value(self, data):
        if 'timeLeftLabel' in data and 'time_left_label' not in data:
            data = {**data, 'time_left_label': data['timeLeftLabel']}
        if 'subCategory' in data and 'sub_category' not in data:
            data = {**data, 'sub_category': data['subCategory']}
        if 'timeSlot' in data and 'time_slot' not in data:
            data = {**data, 'time_slot': data['timeSlot']}
        if 'sourceUrl' in data and 'source_url' not in data:
            data = {**data, 'source_url': data['sourceUrl']}
        if 'status' in data:
            reverse_status = {
                'START': 'not_started',
                'NOT STARTED': 'not_started',
                'not_started': 'not_started',
                'IN REVIEW': 'in_progress',
                'IN PROGRESS': 'in_progress',
                'in_progress': 'in_progress',
                'COMPLETED': 'done',
                'DONE': 'done',
                'done': 'done',
            }
            data = {**data, 'status': reverse_status.get(data['status'], data['status'])}
        return super().to_internal_value(data)


class AnalyzeRequestSerializer(serializers.Serializer):
    linkOrText = serializers.CharField(max_length=10000)

    def validate_linkOrText(self, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise serializers.ValidationError('This field may not be blank.')
        return stripped
