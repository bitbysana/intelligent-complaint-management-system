from .admin import login_admin, dashboard_admin
from .complain import (
    create_complain_step1,
    my_complains,
    agree_response,
    select_complain_department,
)
from .dashboard import logout_view, dashboard_view
from .district_level import signup_district, signup_step2_district, login_district, district_detail
from .post import create_post, posts_list, post_detail
from .provencial_level import signup_provencial, signup_step2_provencial, login_provencial
from .relevent_department import (
    signup_relevent_department,
    signup_step2_relevent_department,
    relevent_department_complains,
    relevent_department_detail,
    relevent_department_complain_detail,
    login_relevent_department,
)
from .user import signup_user, login_user, dashboard_user, user_complain_detail

__all__ = (
    "logout_view",
    "signup_relevent_department",
    "signup_district",
    "signup_provencial",
    "signup_step2_relevent_department",
    "signup_step2_district",
    "signup_step2_provencial",
    "login_relevent_department",
    "login_district",
    "login_provencial",
    "dashboard_view",
    "signup_user",
    "login_user",
    "login_admin",
    "dashboard_user",
    "create_complain_step1",
    "create_post",
    "select_complain_department",
    "my_complains",
    "posts_list",
    "agree_response",
    "relevent_department_complains",
    "relevent_department_complain_detail",
    "user_complain_detail",
    "dashboard_admin",
    "relevent_department_detail",
    "district_detail",
    "post_detail",
)
