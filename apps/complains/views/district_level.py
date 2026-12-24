from django.shortcuts import get_object_or_404, render

from ..forms import DistrictLevelForm
from ..services import build_analytics, with_counts
from ..models import Complain, DistrictLevel, RelevantDepartment
from ..utils import (
    DISTRICT,
    PROVENCIAL,
    login_account,
    role_required,
    signup_account,
    complete_profile,
)


def signup_district(request):
    return signup_account(request, DISTRICT, "complains/district_level/signup_district.html")


@role_required(DISTRICT, profile=False)
def signup_step2_district(request):
    template = "complains/district_level/signup_step2_district.html"
    return complete_profile(request, DISTRICT, DistrictLevelForm, template)


def login_district(request):
    return login_account(request, DISTRICT, "complains/district_level/login_district.html")


@role_required(PROVENCIAL)
def district_detail(request, district_id):
    districts = DistrictLevel.objects.filter(**request.user.provencial_level.area)
    district = get_object_or_404(districts, pk=district_id)

    complains = Complain.objects.complains().in_area(district.area)
    departments = RelevantDepartment.objects.filter(**district.area).order_by("department_name")

    return render(
        request,
        "complains/district_level/district_detail.html",
        {
            "district": district,
            "analytics": build_analytics(complains, "department", "priority"),
            "departments": with_counts(departments, complains, "relevant_department", "pk"),
        },
    )
