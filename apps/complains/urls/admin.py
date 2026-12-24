from django.urls import path

from ..views import login_admin, dashboard_admin

app_name = "complains"


urlpatterns = [
    path("login/admin/", login_admin, name="login_admin"),
    path("dashboard/admin/", dashboard_admin, name="dashboard_admin"),
]
