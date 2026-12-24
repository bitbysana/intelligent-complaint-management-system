from django.db import transaction
from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from .binding import bind_form
from ..forms import LoginForm, SignupForm

MODEL_BACKEND = "django.contrib.auth.backends.ModelBackend"


def next_url(request, role):
    target = request.GET.get("next", "")
    is_safe = url_has_allowed_host_and_scheme(
        target, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    )
    return target if is_safe else role.landing(request.user)


def signup_account(request, role, template):
    if role.matches(request.user):
        return redirect(role.landing(request.user))

    form = bind_form(request, SignupForm)

    if form.is_valid():
        user = form.create_user(role)
        login(request, user, backend=MODEL_BACKEND)
        return redirect(role.landing(user))

    return render(request, template, {"form": form, "role": role})


def login_account(request, role, template):
    if role.matches(request.user):
        return redirect(role.landing(request.user))

    form = bind_form(request, LoginForm)

    if form.is_valid():
        user = form.get_user(request, role)

        if user:
            login(request, user)
            return redirect(next_url(request, role))

        messages.error(request, f"Invalid credentials or not a {role.label} account.")

    return render(request, template, {"form": form, "role": role})


def complete_profile(request, role, form_class, template):
    if not role.needs_profile(request.user):
        return redirect(role.landing(request.user))

    form = bind_form(request, form_class)

    if form.is_valid():
        with transaction.atomic():
            setattr(request.user, role.profile, form.save())
            request.user.save(update_fields=[role.profile])

        messages.success(request, "Signup completed!")
        return redirect(role.home)

    return render(request, template, {"form": form, "role": role})
