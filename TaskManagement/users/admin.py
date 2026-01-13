from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Role, UserProfile

admin.site.register(Role)
admin.site.register(UserProfile)


from django.contrib import admin
from .models import UserProfile
from Task.models import Task

class TaskInline(admin.TabularInline):
    model = Task
    extra = 0
    fields = (
        'title',
        'status',
        'completion_report',
        'worked_hours'
    )
    readonly_fields = ('title',)


