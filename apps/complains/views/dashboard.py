from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

from ..services import build_analytics, with_counts
from ..models import Complain, DistrictLevel, RelevantDepartment
from ..utils import DEPARTMENT, DISTRICT, PROVENCIAL, find_role, home_url


@require_POST
def logout_view(request):
    logout(request)
    return redirect("home")


def department_dashboard(request):
    department = request.user.department
    complains = Complain.objects.complains().filter(relevant_department=department)
    recent = complains.select_related("author").order_by("-created_at")

    return render(
        request,
        "complains/relevent_department/dashboard_relevent_department.html",
        {
            "complains": recent[:5],
            "department": department,
            "analytics": build_analytics(complains, "type", "priority"),
        },
    )


def district_dashboard(request):
    district = request.user.district_level
    complains = Complain.objects.complains().in_area(district.area)
    departments = RelevantDepartment.objects.filter(**district.area).order_by("department_name")

    return render(
        request,
        "complains/district_level/dashboard_district.html",
        {
            "district": district,
            "departments": with_counts(departments, complains, "relevant_department", "pk"),
            "analytics": build_analytics(complains, "department", "type", "priority"),
        },
    )


def provencial_dashboard(request):
    provencial = request.user.provencial_level
    complains = Complain.objects.complains().in_area(provencial.area)
    districts = DistrictLevel.objects.filter(**provencial.area).order_by("district")

    return render(
        request,
        "complains/provencial_level/dashboard_provencial.html",
        {
            "provencial": provencial,
            "districts": with_counts(districts, complains, "district", "district"),
            "analytics": build_analytics(complains, "district", "type", "priority"),
        },
    )


DASHBOARDS = {
    DISTRICT: district_dashboard,
    DEPARTMENT: department_dashboard,
    PROVENCIAL: provencial_dashboard,
}


@login_required
def dashboard_view(request):
    role = find_role(request.user)

    if role is None:
        messages.error(request, "No access to dashboard!")
        return redirect(home_url(request.user))

    if role not in DASHBOARDS or role.needs_profile(request.user):
        return redirect(home_url(request.user))

    return DASHBOARDS[role](request)
