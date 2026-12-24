from django.urls import path

from ..views import signup_user, login_user, dashboard_user, user_complain_detail

app_name = "complains"


urlpatterns = [
    path("signup/user/", signup_user, name="signup_user"),
    path("login/user/", login_user, name="login_user"),
    path("dashboard/user/", dashboard_user, name="dashboard_user"),
    path("my-complain/<str:complain_id>/", user_complain_detail, name="user_complain_detail"),
]
