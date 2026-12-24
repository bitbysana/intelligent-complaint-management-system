from .admin import urlpatterns as admin_urls
from .complain import urlpatterns as complain_urls
from .dashboard import urlpatterns as dashboard_urls
from .district_level import urlpatterns as district_urls
from .post import urlpatterns as post_urls
from .provencial_level import urlpatterns as provencial_urls
from .relevent_department import urlpatterns as relevent_urls
from .user import urlpatterns as user_urls

app_name = "complains"

urlpatterns = (
    admin_urls
    + complain_urls
    + dashboard_urls
    + district_urls
    + post_urls
    + provencial_urls
    + relevent_urls
    + user_urls
)

__all__ = ("urlpatterns",)
