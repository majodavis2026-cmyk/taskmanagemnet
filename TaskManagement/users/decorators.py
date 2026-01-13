# from django.shortcuts import redirect
# from django.core.exceptions import PermissionDenied
#
# def admin_required(view_func):
#     def wrapper(request, *args, **kwargs):
#         if not request.user.is_authenticated:
#             return redirect('login')
#
#         role = getattr(request.user.profile.role, 'name', None)
#
#         if role not in ['ADMIN', 'SUPERADMIN']:
#             raise PermissionDenied("Admin access required")
#
#         return view_func(request, *args, **kwargs)
#     return wrapper


from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from functools import wraps

# ------------------------
# Role check functions
# ------------------------
def is_superadmin(user):
    """
    Check if the user is a SUPERADMIN.
    """
    return hasattr(user, 'profile') and user.profile.role.name == 'SUPERADMIN'


def is_admin(user):
    """
    Check if the user is an ADMIN.
    """
    return hasattr(user, 'profile') and user.profile.role.name == 'ADMIN'


def is_user(user):
    """
    Check if the user is a regular USER.
    """
    return hasattr(user, 'profile') and user.profile.role.name == 'USER'


# ------------------------
# Decorators
# ------------------------

def superadmin_required(view_func):
    """
    Decorator for views: only SUPERADMIN can access.
    """
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not is_superadmin(request.user):
            return HttpResponseForbidden("Access denied: SUPERADMIN only")
        return view_func(request, *args, **kwargs)
    return wrapper


def admin_required(view_func):
    """
    Decorator for views: only ADMIN can access.
    """
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not is_admin(request.user):
            return HttpResponseForbidden("Access denied: ADMIN only")
        return view_func(request, *args, **kwargs)
    return wrapper


def user_required(view_func):
    """
    Decorator for views: only USER can access.
    """
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not is_user(request.user):
            return HttpResponseForbidden("Access denied: USER only")
        return view_func(request, *args, **kwargs)
    return wrapper
