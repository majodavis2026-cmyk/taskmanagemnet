from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import HttpResponseForbidden

from .models import Role, UserProfile
from .permissions import is_user
from .decorators import superadmin_required, admin_required

from Task.models import Task


# ------------------------
# Authentication
# ------------------------
# def admin_login(request):
#     if request.method == 'POST':
#         user = authenticate(
#             username=request.POST.get('username'),
#             password=request.POST.get('password')
#         )
#
#         if user and user.profile.role.name in ['ADMIN', 'SUPERADMIN']:
#             login(request, user)
#             return redirect('admin-dashboard')
#
#         return render(request, 'admin_panel/login.html', {
#             'error': 'Invalid credentials or access denied'
#         })
#
#     return render(request, 'admin_panel/login.html')


def admin_login(request):
    if request.method == 'POST':
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request, user)

            role = user.profile.role.name

            if role == 'SUPERADMIN':
                return redirect('superadmin-dashboard')

            elif role == 'ADMIN':
                return redirect('admin-dashboard')

            elif role == 'USER':
                return redirect('user-tasks')

        return render(request, 'admin_panel/login.html', {
            'error': 'Invalid credentials'
        })

    return render(request, 'admin_panel/login.html')


@login_required
def dashboard(request):
    role = request.user.profile.role.name
    if role not in ['ADMIN', 'SUPERADMIN']:
        return redirect('admin-login')
    return render(request, 'admin_panel/dashboard.html')


# ------------------------
# SuperAdmin Views
# ------------------------
@superadmin_required
def superadmin_dashboard(request):
    return render(request, 'admin_panel/superadmin/dashboard.html')


@superadmin_required
def manage_users(request):
    users = User.objects.filter(profile__role__name='USER')
    return render(request, 'admin_panel/superadmin/users.html', {
        'users': users
    })


@superadmin_required
def manage_admins(request):
    admins = User.objects.filter(profile__role__name='ADMIN')
    return render(request, 'admin_panel/superadmin/admins.html', {
        'admins': admins
    })


@superadmin_required
def assign_users_to_admin(request):
    users = User.objects.filter(profile__role__name='USER')
    admins = User.objects.filter(profile__role__name='ADMIN')

    if request.method == 'POST':
        user = get_object_or_404(User, id=request.POST.get('user'))
        admin = get_object_or_404(User, id=request.POST.get('admin'))
        user.profile.admin = admin
        user.profile.save()

    return render(request, 'admin_panel/superadmin/assign.html', {
        'users': users,
        'admins': admins
    })


@superadmin_required
def view_all_reports(request):
    tasks = Task.objects.filter(status='COMPLETED')
    return render(request, 'reports/all_reports.html', {
        'tasks': tasks
    })


# ------------------------
# Admin Views
# ------------------------
@admin_required
def admin_dashboard(request):
    return render(request, 'admin_panel/admin/dashboard.html')


@admin_required
def create_task(request):
    users = User.objects.filter(profile__admin=request.user)

    if request.method == 'POST':
        Task.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            assigned_to_id=request.POST.get('assigned_to'),
            due_date=request.POST.get('due_date'),
            status='PENDING'
        )
        return redirect('admin-view-tasks')

    return render(request, 'admin_panel/admin/create.html', {
        'users': users
    })


@admin_required
def view_user_tasks(request):
    tasks = Task.objects.filter(
        assigned_to__profile__admin=request.user
    )
    return render(request, 'admin_panel/admin/tasks.html', {
        'tasks': tasks
    })


@admin_required
def view_task_reports(request):
    tasks = Task.objects.filter(
        status='COMPLETED',
        assigned_to__profile__admin=request.user
    )
    return render(request, 'admin_panel/admin/reports.html', {
        'tasks': tasks
    })


# ------------------------
# User Views
# ------------------------
@login_required
def user_tasks(request):
    if not is_user(request.user):
        return HttpResponseForbidden("Access denied")

    tasks = Task.objects.filter(assigned_to=request.user)
    return render(request, 'user_panel/complete_task.html', {

        'tasks': tasks
    })


@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, assigned_to=request.user)

    if request.method == 'POST':
        task.status = request.POST.get('status')
        # task.status = 'COMPLETED'
        task.completion_report = request.POST.get('completion_report')
        task.worked_hours = request.POST.get('worked_hours')
        task.save()
        return redirect('user-tasks')

    return render(request, 'user_panel/complete_task.html', {
        'task': task
    })






# from django.shortcuts import render
#



# # Create your views here.
#
#
# from django.shortcuts import render, redirect
# from django.contrib.auth import authenticate, login
# from django.contrib.auth.decorators import login_required
#
# def admin_login(request):
#     if request.method == 'POST':
#         user = authenticate(
#             username=request.POST['username'],
#             password=request.POST['password']
#         )
#
#         if user and user.profile.role.name in ['ADMIN', 'SUPERADMIN']:
#             login(request, user)
#             return redirect('admin-dashboard')
#
#         return render(request, 'admin_panel/login.html', {
#             'error': 'Invalid credentials or access denied'
#         })
#
#     return render(request, 'admin_panel/login.html')
#
#
# @login_required
# def dashboard(request):
#     role = request.user.profile.role.name
#
#     if role not in ['ADMIN', 'SUPERADMIN']:
#         return redirect('admin-login')
#
#     return render(request, 'admin_panel/dashboard.html')
#
#
#
# from django.contrib.auth.decorators import login_required
# from django.http import HttpResponseForbidden
# from .permissions import is_superadmin
#
# def superadmin_required(view_func):
#     def wrapper(request, *args, **kwargs):
#         if not is_superadmin(request.user):
#             return HttpResponseForbidden("Access denied")
#         return view_func(request, *args, **kwargs)
#     return login_required(wrapper)
#
#
# @superadmin_required
# def superadmin_dashboard(request):
#     return render(request, 'admin_panel/superadmin/dashboard.html')
#
#
# from django.contrib.auth.models import User
# from .models import Role, UserProfile
#
# @superadmin_required
# def manage_users(request):
#     users = User.objects.filter(profile__role__name='USER')
#     return render(request, 'admin_panel/superadmin/users.html', {
#         'users': users
#     })
#
# from users.decorators import admin_required
#
# @admin_required
# def admin_dashboard(request):
#     return render(request, 'admin_panel/admin/dashboard.html')
#
#
# from Task.models import Task
# from django.contrib.auth.models import User
#
# @admin_required
# def create_task(request):
#     users = User.objects.filter(profile__admin=request.user)
#
#     if request.method == 'POST':
#         Task.objects.create(
#             title=request.POST['title'],
#             description=request.POST['description'],
#             assigned_to_id=request.POST['assigned_to'],
#             due_date=request.POST['due_date'],
#             status='PENDING'
#         )
#         return redirect('admin-view-tasks')
#
#     return render(request, 'admin_panel/admin/create_task.html', {
#         'users': users
#     })
#
#
# @admin_required
# def view_user_tasks(request):
#     tasks = Task.objects.filter(
#         assigned_to__profile__admin=request.user
#     )
#     return render(request, 'admin_panel/admin/tasks.html', {
#         'tasks': tasks
#     })
#
#
# @admin_required
# def view_task_reports(request):
#     tasks = Task.objects.filter(
#         status='COMPLETED',
#         assigned_to__profile__admin=request.user
#     )
#     return render(request, 'admin_panel/admin/reports.html', {
#         'tasks': tasks
#     })
#
#
# from django.contrib.auth.decorators import login_required
# from .permissions import is_user
# from Task.models import Task
# from django.shortcuts import render
#
# @login_required
# def user_tasks(request):
#     if not is_user(request.user):
#         return render(request, '403.html')
#
#     tasks = Task.objects.filter(assigned_to=request.user)
#     return render(request, 'user_panel/tasks.html', {
#         'tasks': tasks
#     })
#
#
# @login_required
# def complete_task(request, task_id):
#     task = Task.objects.get(id=task_id, assigned_to=request.user)
#
#     if request.method == 'POST':
#         task.status = 'COMPLETED'
#         task.completion_report = request.POST['completion_report']
#         task.worked_hours = request.POST['worked_hours']
#         task.save()
#         return redirect('user-tasks')
#
#     return render(request, 'user_panel/complete_task.html', {
#         'task': task
#     })
#
#
#
#
#
#
# @superadmin_required
# def manage_admins(request):
#     admins = User.objects.filter(profile__role__name='ADMIN')
#     return render(request, 'admin_panel/superadmin/admins.html', {
#         'admins': admins
#     })
#
#
# @superadmin_required
# def manage_admins(request):
#     admins = User.objects.filter(profile__role__name='ADMIN')
#     return render(request, 'admin_panel/superadmin/admins.html', {
#         'admins': admins
#     })
# @superadmin_required
# def assign_users_to_admin(request):
#     users = User.objects.filter(profile__role__name='USER')
#     admins = User.objects.filter(profile__role__name='ADMIN')
#
#     if request.method == 'POST':
#         user_id = request.POST['user']
#         admin_id = request.POST['admin']
#         user = User.objects.get(id=user_id)
#         admin = User.objects.get(id=admin_id)
#         user.profile.admin = admin
#         user.profile.save()
#
#     return render(request, 'admin_panel/superadmin/assign.html', {
#         'users': users,
#         'admins': admins
#     })
#
#
#
# from django.shortcuts import render
# from django.contrib.auth.decorators import login_required
# from .decorators import admin_required
# from Task.models import Task
#
# @login_required
# @admin_required
# def view_all_reports(request):
#     tasks = Task.objects.filter(status='COMPLETED')
#
#     return render(request, 'reports/all_reports.html', {
#         'tasks': tasks
#     })
#
#
#
