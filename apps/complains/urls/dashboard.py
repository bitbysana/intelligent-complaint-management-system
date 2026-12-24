from django.urls import path

from ..views import logout_view, dashboard_view

app_name = "complains"


urlpatterns = [
    path("logout/", logout_view, name="logout"),
    path("dashboard/", dashboard_view, name="dashboard"),
]
