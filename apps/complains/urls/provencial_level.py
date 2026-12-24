from django.urls import path

from ..views import signup_provencial, signup_step2_provencial, login_provencial

app_name = "complains"


urlpatterns = [
    path("signup/provencial/", signup_provencial, name="signup_provencial"),
    path("signup/provencial/details/", signup_step2_provencial, name="signup_step2_provencial"),
    path("login/provencial/", login_provencial, name="login_provencial"),
]
