from django.urls import path

from ..views import (
    my_complains,
    agree_response,
    create_complain_step1,
    select_complain_department,
)

app_name = "complains"


urlpatterns = [
    path("complain/create/", create_complain_step1, name="create_complain_step1"),
    path(
        "complain/select-department/<str:complain_id>/",
        select_complain_department,
        name="select_complain_department",
    ),
    path("complains/my/", my_complains, name="my_complains"),
    path("complain/<str:complain_id>/agree/", agree_response, name="agree_response"),
]
