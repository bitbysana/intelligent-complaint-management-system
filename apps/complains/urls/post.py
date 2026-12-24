from django.urls import path

from ..views import create_post, posts_list, post_detail

app_name = "complains"


urlpatterns = [
    path("post/create/", create_post, name="create_post"),
    path("posts/my/", posts_list, name="posts_list"),
    path("posts/<str:complain_id>/", post_detail, name="post_detail"),
]
