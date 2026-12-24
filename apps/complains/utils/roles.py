from dataclasses import dataclass


@dataclass(frozen=True)
class Role:
    flag: str
    label: str
    home: str
    login: str
    signup: str = ""
    profile: str = ""
    profile_step: str = ""

    def matches(self, user):
        return getattr(user, self.flag, False)

    def needs_profile(self, user):
        return bool(self.profile) and getattr(user, self.profile) is None

    def landing(self, user):
        return self.profile_step if self.needs_profile(user) else self.home


USER = Role(
    flag="is_user",
    label="User",
    home="complains:dashboard_user",
    login="complains:login_user",
    signup="complains:signup_user",
)

DEPARTMENT = Role(
    flag="is_relevant_department",
    label="Department",
    home="complains:dashboard",
    login="complains:login_relevent_department",
    signup="complains:signup_relevent_department",
    profile="department",
    profile_step="complains:signup_step2_relevent_department",
)

DISTRICT = Role(
    flag="is_district_level",
    label="District",
    home="complains:dashboard",
    login="complains:login_district",
    signup="complains:signup_district",
    profile="district_level",
    profile_step="complains:signup_step2_district",
)

PROVENCIAL = Role(
    flag="is_provencial_level",
    label="Provincial",
    home="complains:dashboard",
    login="complains:login_provencial",
    signup="complains:signup_provencial",
    profile="provencial_level",
    profile_step="complains:signup_step2_provencial",
)

ADMIN = Role(
    flag="is_staff",
    label="Admin",
    home="complains:dashboard_admin",
    login="complains:login_admin",
)

ROLES = (DEPARTMENT, DISTRICT, PROVENCIAL, USER, ADMIN)


def find_role(user):
    return next((role for role in ROLES if role.matches(user)), None)


def home_url(user):
    role = find_role(user)
    return role.landing(user) if role else USER.login
