from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from shared.enums import ComplainStatus
from ..models import Complain, RelevantDepartment
from ..services import build_analytics, submit_response
from ..forms import RelevantDepartmentForm, ResponseForm
from ..utils import (
    DISTRICT,
    bind_form,
    DEPARTMENT,
    login_account,
    role_required,
    list_complains,
    signup_account,
    complete_profile,
)

DEPARTMENT_STATUSES = (
    ComplainStatus.PENDING,
    ComplainStatus.RESPONDED,
    ComplainStatus.SOLVED,
)


def signup_relevent_department(request):
    template = "complains/relevent_department/signup_relevent_department.html"
    return signup_account(request, DEPARTMENT, template)


@role_required(DEPARTMENT, profile=False)
def signup_step2_relevent_department(request):
    template = "complains/relevent_department/signup_step2_relevent_department.html"
    return complete_profile(request, DEPARTMENT, RelevantDepartmentForm, template)


def login_relevent_department(request):
    template = "complains/relevent_department/login_relevent_department.html"
    return login_account(request, DEPARTMENT, template)


@role_required(DEPARTMENT)
def relevent_department_complains(request):
    complains = Complain.objects.complains().filter(relevant_department=request.user.department)
    complains = complains.select_related("author").order_by("-created_at")

    return render(
        request,
        "complains/relevent_department/relevent_department_complains.html",
        list_complains(request, complains, statuses=DEPARTMENT_STATUSES),
    )


@role_required(DEPARTMENT)
def relevent_department_complain_detail(request, complain_id):
    complains = Complain.objects.complains().filter(relevant_department=request.user.department)
    complain = get_object_or_404(complains.select_related("author"), complain_id=complain_id)

    if request.method == "POST" and complain.status == ComplainStatus.SOLVED:
        messages.info(request, "This complaint is already solved.")
        return redirect("complains:relevent_department_complains")

    form = bind_form(request, ResponseForm, instance=complain)

    if form.is_valid():
        submit_response(form, request.user)
        messages.success(request, "Response submitted to the user.")
        return redirect("complains:relevent_department_complains")

    return render(
        request,
        "complains/relevent_department/relevent_department_complain_detail.html",
        {"form": form, "complain": complain},
    )


@role_required(DISTRICT)
def relevent_department_detail(request, department_id):
    departments = RelevantDepartment.objects.filter(**request.user.district_level.area)
    department = get_object_or_404(departments, pk=department_id)
    complains = Complain.objects.complains().filter(relevant_department=department)

    return render(
        request,
        "complains/relevent_department/relevent_department_detail.html",
        {
            "department": department,
            "analytics": build_analytics(complains, "type", "priority"),
        },
    )
