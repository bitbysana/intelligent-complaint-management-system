from django.urls import reverse

from .utils import ADMIN, DEPARTMENT, DISTRICT, PROVENCIAL, USER, find_role

NAVIGATION = {
    USER.flag: (
        ("Workspace", (("Dashboard", "dashboard", "dashboard_user", ()),)),
        (
            "Complaints",
            (
                (
                    "My complaints",
                    "list",
                    "my_complains",
                    ("user_complain_detail", "select_complain_department"),
                ),
                ("New complaint", "plus", "create_complain_step1", ()),
            ),
        ),
        (
            "Posts",
            (
                ("My posts", "post", "posts_list", ("post_detail",)),
                ("New post", "edit", "create_post", ()),
            ),
        ),
    ),
    DEPARTMENT.flag: (
        ("Workspace", (("Dashboard", "dashboard", "dashboard", ()),)),
        (
            "Complaints",
            (
                (
                    "Received",
                    "list",
                    "relevent_department_complains",
                    ("relevent_department_complain_detail",),
                ),
            ),
        ),
    ),
    DISTRICT.flag: (
        ("Workspace", (("Dashboard", "dashboard", "dashboard", ("relevent_department_detail",)),)),
    ),
    PROVENCIAL.flag: (
        ("Workspace", (("Dashboard", "dashboard", "dashboard", ("district_detail",)),)),
    ),
    ADMIN.flag: (
        ("Workspace", (("Dashboard", "dashboard", "dashboard_admin", ("post_detail",)),)),
    ),
}


def build_group(title, links, current):
    items = [
        {
            "icon": f"complains/components/icons/{icon}.html",
            "label": label,
            "url": reverse(f"complains:{name}"),
            "is_active": current in (name, *related),
        }
        for label, icon, name, related in links
    ]
    return {"title": title, "items": items}


def workspace(request):
    role = find_role(getattr(request, "user", None))

    if role is None or request.resolver_match is None:
        return {}

    current = request.resolver_match.url_name
    groups = [build_group(title, links, current) for title, links in NAVIGATION[role.flag]]

    return {"workspace_role": role, "navigation": groups}
