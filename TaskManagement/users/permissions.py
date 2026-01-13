def is_superadmin(user):
    return (
        hasattr(user, 'profile') and
        user.profile.role and
        user.profile.role.name == 'SUPERADMIN'
    )


def is_admin(user):
    return (
        hasattr(user, 'profile') and
        user.profile.role and
        user.profile.role.name == 'ADMIN'
    )


def is_user(user):
    return (
        hasattr(user, 'profile') and
        user.profile.role and
        user.profile.role.name == 'USER'
    )

def is_admin_or_superadmin(user):
    return is_admin(user) or is_superadmin(user)


from rest_framework.permissions import BasePermission

class IsAdminOrSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        if not hasattr(request.user, 'profile'):
            return False
        return request.user.profile.role.name in ['ADMIN', 'SUPERADMIN']


def is_admin(user):
    return (
        user.is_authenticated and
        hasattr(user, 'profile') and
        user.profile.role.name == 'ADMIN'
    )
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from .permissions import is_admin

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not is_admin(request.user):
            return HttpResponseForbidden("Access denied")
        return view_func(request, *args, **kwargs)
    return login_required(wrapper)

def is_user(user):
    return (
        user.is_authenticated and
        hasattr(user, 'profile') and
        user.profile.role.name == 'USER'
    )

