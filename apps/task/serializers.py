from rest_framework import serializers
from .models import Task
from django.utils import timezone
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model=Task
        fields="__all__"
        read_only_fields=["user","status","created_at","updated_at"]

    def validate_due_date(self, value):
        # If datetime is naive → convert to IST
        if timezone.is_naive(value):
            value = timezone.make_aware(value, timezone.get_current_timezone())
        return value