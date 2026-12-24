from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from ..forms import PostForm
from ..models import Complain
from ..services import submit_post
from ..utils import USER, bind_form, list_complains, role_required


@role_required(USER)
def create_post(request):
    form = bind_form(request, PostForm)

    if form.is_valid():
        submit_post(form, request.user)
        messages.success(request, "Post created successfully.")
        return redirect("complains:posts_list")

    return render(request, "complains/posts/create_post.html", {"form": form})


@role_required(USER)
def posts_list(request):
    posts = Complain.objects.posts().filter(author=request.user).order_by("-created_at")
    context = list_complains(request, posts, statuses=())

    return render(request, "complains/posts/my_posts.html", context)


@login_required
def post_detail(request, complain_id):
    posts = Complain.objects.posts().select_related("author")

    if not request.user.is_staff:
        posts = posts.filter(author=request.user)

    post = get_object_or_404(posts, post_id=complain_id)

    return render(request, "complains/posts/post_detail.html", {"complain": post})
