from django.contrib import messages
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404, redirect, render

from shared.enums import ComplainStatus
from ..models import Complain, RelevantDepartment
from ..forms import ComplainForm, DepartmentChoiceForm
from ..utils import USER, bind_form, list_complains, role_required
from ..services import assign_department, confirm_response, submit_complain


def get_own_complain(request, complain_id):
    complains = Complain.objects.complains().select_related("relevant_department")
    return get_object_or_404(complains, complain_id=complain_id, author=request.user)


@role_required(USER)
def create_complain_step1(request):
    form = bind_form(request, ComplainForm)

    if form.is_valid():
        complain = submit_complain(form, request.user)
        return redirect("complains:select_complain_department", complain_id=complain.complain_id)

    return render(request, "complains/complain/create_complain_step1.html", {"form": form})


@role_required(USER)
def select_complain_department(request, complain_id):
    complain = get_own_complain(request, complain_id)

    if complain.status != ComplainStatus.AWAITING:
        messages.info(request, "This complaint already has a department.")
        return redirect("complains:user_complain_detail", complain_id=complain_id)

    departments = RelevantDepartment.objects.filter(**complain.area)
    form = bind_form(request, DepartmentChoiceForm, departments=departments)

    if form.is_valid():
        if assign_department(complain, form.cleaned_data["department_id"]):
            messages.success(request, "Complaint submitted successfully!")

        return redirect("complains:my_complains")

    return render(
        request,
        "complains/complain/select_complain_department.html",
        {"form": form, "complain": complain, "departments": departments},
    )


@role_required(USER)
def my_complains(request):
    complains = Complain.objects.complains().filter(author=request.user).order_by("-created_at")
    complains = complains.select_related("relevant_department")

    return render(
        request, "complains/complain/my_complains.html", list_complains(request, complains)
    )


@require_POST
@role_required(USER)
def agree_response(request, complain_id):
    complain = get_own_complain(request, complain_id)

    if confirm_response(complain):
        messages.success(request, "You agreed to the department's response.")
    else:
        messages.info(request, "There is no open response to agree to.")

    return redirect("complains:my_complains")
