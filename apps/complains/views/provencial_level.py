from ..forms import ProvencialLevelForm
from ..utils import (
    PROVENCIAL,
    login_account,
    role_required,
    signup_account,
    complete_profile,
)


def signup_provencial(request):
    return signup_account(request, PROVENCIAL, "complains/provencial_level/signup_provencial.html")


@role_required(PROVENCIAL, profile=False)
def signup_step2_provencial(request):
    template = "complains/provencial_level/signup_step2_provencial.html"
    return complete_profile(request, PROVENCIAL, ProvencialLevelForm, template)


def login_provencial(request):
    return login_account(request, PROVENCIAL, "complains/provencial_level/login_provencial.html")
