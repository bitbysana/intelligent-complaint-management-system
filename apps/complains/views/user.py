from django.shortcuts import render

from ..models import Complain
from ..services import build_analytics
from .complain import get_own_complain
from ..utils import USER, login_account, role_required, signup_account


def signup_user(request):
    return signup_account(request, USER, "complains/user/signup_user.html")


def login_user(request):
    return login_account(request, USER, "complains/user/login_user.html")


@role_required(USER)
def dashboard_user(request):
    complains = Complain.objects.complains().filter(author=request.user)
    recent = complains.select_related("relevant_department").order_by("-created_at")

    return render(
        request,
        "complains/user/dashboard_user.html",
        {
            "complains": recent[:5],
            "analytics": build_analytics(complains, "type", "priority"),
        },
    )


@role_required(USER)
def user_complain_detail(request, complain_id):
    complain = get_own_complain(request, complain_id)
    return render(request, "complains/user/user_complain_detail.html", {"complain": complain})
