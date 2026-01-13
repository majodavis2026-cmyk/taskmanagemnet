from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'status',
            'due_date',
        ]


from rest_framework import serializers
from .models import Task

class TaskUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            'status',
            'completion_report',
            'worked_hours',
        ]

    def validate(self, data):
        status = data.get('status')

        if status == 'COMPLETED':
            if not data.get('completion_report'):
                raise serializers.ValidationError(
                    {"completion_report": "This field is required when completing a task."}
                )
            if data.get('worked_hours') is None:
                raise serializers.ValidationError(
                    {"worked_hours": "This field is required when completing a task."}
                )

        return data


from rest_framework import serializers
from .models import Task

class TaskReportSerializer(serializers.ModelSerializer):
    assigned_to = serializers.StringRelatedField()

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'assigned_to',
            'status',
            'completion_report',
            'worked_hours',
            'due_date'
        ]

