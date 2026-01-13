from django.urls import path, include
from django.contrib.auth.views import LogoutView

from .views import (
    admin_login,
    dashboard,
    superadmin_dashboard,
    manage_users,
    manage_admins,
    assign_users_to_admin,
    admin_dashboard,
    view_user_tasks,
    view_task_reports,
    create_task,
    complete_task,
    user_tasks,
    view_all_reports,
)

urlpatterns = [

    # Authentication
    path('login/', admin_login, name='admin-login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # Dashboards
    path('dashboard/', dashboard, name='dashboard'),
    path('superadmin/', superadmin_dashboard, name='superadmin-dashboard'),

    # SuperAdmin management
    path('superadmin/users/', manage_users, name='manage-users'),
    path('superadmin/admins/', manage_admins, name='manage-admins'),
    path('superadmin/assign/', assign_users_to_admin, name='assign-users'),
    path('superadmin/reports/', view_all_reports, name='all-reports'),

    # Admin
    path('admin/dashboard/', admin_dashboard, name='admin-dashboard'),
    path('admin/tasks/create/', create_task, name='admin-create-task'),
    path('admin/tasks/', view_user_tasks, name='admin-view-tasks'),
    path('admin/reports/', view_task_reports, name='admin-reports'),

    # User
    path('tasks/', user_tasks, name='user-tasks'),
    path('tasks/<int:task_id>/complete/', complete_task, name='complete-task'),

    # ✅ Include Task app URLs
    path('', include('Task.urls')),
]



# from django.urls import path
# from django.contrib.auth.views import LogoutView
#
# from .views import (
#     admin_login,
#     dashboard,
#     superadmin_dashboard,
#     manage_users,
#     manage_admins,
#     assign_users_to_admin,
#     admin_dashboard,
#     view_user_tasks,
#     view_task_reports,
#     create_task,
#     complete_task,
#     user_tasks,
#     view_all_reports,
# )
#
# from Task.views import view_all_tasks
#
#
# urlpatterns = [
#
#     # ------------------------
#     # Authentication
#     # ------------------------
#     path('login/', admin_login, name='admin-login'),
#     path('logout/', LogoutView.as_view(), name='logout'),
#
#     # ------------------------
#     # Common dashboard (role-based redirect page if needed)
#     # ------------------------
#     path('dashboard/', dashboard, name='dashboard'),
#
#     # ------------------------
#     # SuperAdmin URLs
#     # ------------------------
#     path('superadmin/', superadmin_dashboard, name='superadmin-dashboard'),
#     path('superadmin/users/', manage_users, name='manage-users'),
#     path('superadmin/admins/', manage_admins, name='manage-admins'),
#     path('superadmin/assign/', assign_users_to_admin, name='assign-users'),
#     path('superadmin/tasks/', view_all_tasks, name='all-tasks'),
#     path('superadmin/reports/', view_all_reports, name='all-reports'),
#
#     # ------------------------
#     # Admin URLs
#     # ------------------------
#     path('admin/dashboard/', admin_dashboard, name='admin-dashboard'),
#     path('admin/tasks/create/', create_task, name='admin-create-task'),
#     path('admin/tasks/', view_user_tasks, name='admin-view-tasks'),
#     path('admin/reports/', view_task_reports, name='admin-reports'),
#
#     # ------------------------
#     # User URLs
#     # ------------------------
#     path('tasks/', user_tasks, name='user-tasks'),
#     path('tasks/<int:task_id>/complete/', complete_task, name='complete-task'),
# ]
