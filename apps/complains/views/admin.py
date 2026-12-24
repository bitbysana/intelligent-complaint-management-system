from django.shortcuts import render

from ..models import Complain
from ..services import build_analytics
from ..utils import ADMIN, list_complains, login_account, role_required


def login_admin(request):
    return login_account(request, ADMIN, "complains/admin/login_admin.html")


@role_required(ADMIN)
def dashboard_admin(request):
    posts = Complain.objects.posts().select_related("author").order_by("-created_at")

    context = {
        "analytics": build_analytics(
            Complain.objects.complains(), "type", "priority", "district", "department"
        ),
        **list_complains(request, posts, statuses=()),
    }

    return render(request, "complains/admin/dashboard_admin.html", context)
