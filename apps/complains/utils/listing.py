from urllib.parse import urlencode
from django.core.paginator import Paginator

from ..services import status_counts
from shared.enums import ComplainStatus

PAGE_SIZE = 10


def list_complains(request, complains, statuses=tuple(ComplainStatus)):
    query = request.GET.get("q", "").strip()
    status = request.GET.get("status", "")

    if query:
        complains = complains.search(query)

    tabs = []

    if statuses:
        counts = status_counts(complains)
        tabs = [("", "All", counts["total"])]
        tabs += [(item.value, item.label, counts[item.value]) for item in statuses]

    if status in statuses:
        complains = complains.with_status(status)
    else:
        status = ""

    filters = {name: value for name, value in (("q", query), ("status", status)) if value}
    page = Paginator(complains, PAGE_SIZE).get_page(request.GET.get("page"))

    return {
        "tabs": tabs,
        "query": query,
        "status": status,
        "complains": page,
        "filters": urlencode(filters),
    }
