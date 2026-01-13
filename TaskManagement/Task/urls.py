# from django.urls import path
# from .views import UserTaskListView, TaskUpdateView, TaskReportView
#
# urlpatterns = [
#     path('tasks/', UserTaskListView.as_view(), name='user-tasks'),
#     path('tasks/<int:id>/', TaskUpdateView.as_view(), name='task-update'),
#     path('tasks/<int:id>/report/', TaskReportView.as_view(), name='task-report'),
# ]



from django.urls import path
from .views import (
    UserTaskListView,
    TaskUpdateView,
    TaskReportView,
    view_all_tasks,
)

urlpatterns = [
    # User task URLs
    path('tasks/', UserTaskListView.as_view(), name='user-tasks'),
    path('tasks/<int:id>/', TaskUpdateView.as_view(), name='task-update'),
    path('tasks/<int:id>/report/', TaskReportView.as_view(), name='task-report'),

    # SuperAdmin
    path('superadmin/tasks/', view_all_tasks, name='all-tasks'),
]
