from functools import wraps
from django.urls import reverse
from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.auth.views import redirect_to_login

from .roles import home_url


def role_required(role, profile=True):
    def decorator(view):
        @wraps(view)
        def wrapper(request, *args, **kwargs):
            user = request.user

            if not user.is_authenticated:
                return redirect_to_login(request.get_full_path(), reverse(role.login))

            if not role.matches(user):
                messages.error(request, "Access denied.")
                return redirect(home_url(user))

            if profile and role.needs_profile(user):
                messages.info(request, "Please complete your details first.")
                return redirect(role.profile_step)

            return view(request, *args, **kwargs)

        return wrapper

    return decorator
