from django.urls import path

from .views import (
    UserLoginView,
    AdminLoginView,
    UserCreateView,
    CurrentUserView,
    ForgotPasswordView,
    ResetPasswordConfirmView,
    PasswordResetTokenValidationView,
)

urlpatterns = [
    path("login/", UserLoginView.as_view(), name="user-login"),
    path("me/", CurrentUserView.as_view(), name="current-user"),
    path("users/", UserCreateView.as_view(), name="user-create"),
    path("admin-login/", AdminLoginView.as_view(), name="admin-login"),
    path("forgot-password/", ForgotPasswordView.as_view(), name="forgot-password"),
    path(
        "reset-password-confirm/",
        ResetPasswordConfirmView.as_view(),
        name="reset-password-confirm",
    ),
    path(
        "validate-reset-token/",
        PasswordResetTokenValidationView.as_view(),
        name="validate-reset-token",
    ),
]
