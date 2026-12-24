from django.urls import path

from ..views import (
    login_district,
    district_detail,
    signup_district,
    signup_step2_district,
)

app_name = "complains"


urlpatterns = [
    path("signup/district/", signup_district, name="signup_district"),
    path("signup/district/details/", signup_step2_district, name="signup_step2_district"),
    path("login/district/", login_district, name="login_district"),
    path("district/detail/<str:district_id>/", district_detail, name="district_detail"),
]
