from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """
    Admin configuration for Task model.
    """

    # Columns shown in admin list view
    list_display = (
        'title',
        'assigned_to',
        'status',
        'due_date',
        'worked_hours',
    )

    # Filters on right side
    list_filter = (
        'status',
        'due_date',
    )

    # Search functionality
    search_fields = (
        'title',
        'description',
        'assigned_to__username',
    )

    # Ordering
    ordering = ('-due_date',)

    # Read-only fields (user should not edit after completion)
    readonly_fields = (
        'completion_report',
        'worked_hours',
    )

    # Field layout in admin form
    fieldsets = (
        ('Task Details', {
            'fields': (
                'title',
                'description',
                'assigned_to',
                'due_date',
                'status',
            )
        }),
        ('Completion Details', {
            'fields': (
                'completion_report',
                'worked_hours',
            ),
            'classes': ('collapse',),  # collapsible section
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        """
        Make completion fields editable only when task is completed.
        """
        if obj and obj.status == 'COMPLETED':
            return ()
        return self.readonly_fields



from django.contrib import admin
from .models import Task

class TaskInline(admin.TabularInline):
    model = Task
    extra = 0
    fields = (
        'title',
        'status',
        'due_date',
        'completion_report',
        'worked_hours'
    )
    readonly_fields = ('title', 'due_date')
