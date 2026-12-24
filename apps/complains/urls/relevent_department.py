from django.urls import path

from ..views import (
    login_relevent_department,
    relevent_department_detail,
    signup_relevent_department,
    relevent_department_complains,
    signup_step2_relevent_department,
    relevent_department_complain_detail,
)

app_name = "complains"


urlpatterns = [
    path("signup/department/", signup_relevent_department, name="signup_relevent_department"),
    path(
        "signup/department/details/",
        signup_step2_relevent_department,
        name="signup_step2_relevent_department",
    ),
    path("login/department/", login_relevent_department, name="login_relevent_department"),
    path(
        "department/complains/", relevent_department_complains, name="relevent_department_complains"
    ),
    path(
        "department/complain/<str:complain_id>/",
        relevent_department_complain_detail,
        name="relevent_department_complain_detail",
    ),
    path(
        "department/detail/<str:department_id>/",
        relevent_department_detail,
        name="relevent_department_detail",
    ),
]
