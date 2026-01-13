from rest_framework.permissions import BasePermission
from .permissions import (
    is_superadmin,
    is_admin,
    is_user,
    is_admin_or_superadmin
)


class IsSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        return is_superadmin(request.user)


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return is_admin(request.user)


class IsUser(BasePermission):
    def has_permission(self, request, view):
        return is_user(request.user)


class IsAdminOrSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        return is_admin_or_superadmin(request.user)


def is_superadmin(user):
    return (
        user.is_authenticated and
        hasattr(user, 'userprofile') and
        user.userprofile.role.name == 'SUPERADMIN'
    )
