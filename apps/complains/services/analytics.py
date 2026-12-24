from django.utils import timezone
from django.db.models import Count
from django.db.models.functions import TruncMonth

from ..managers import STATUS_FILTERS
from shared.enums import ComplainStatus
from constants import (
    DISTRICT_CHOICES,
    PRIORITY_CHOICES,
    COMPLAIN_TYPE_CHOICES,
    DEPARTMENT_NAME_CHOICES,
)

TREND_MONTHS = 6

EMPTY_COUNTS = {"received": 0, "solved": 0}

BREAKDOWNS = {
    "type": ("By type", "complain_type", COMPLAIN_TYPE_CHOICES),
    "priority": ("By priority", "priority", PRIORITY_CHOICES),
    "district": ("By district", "district", DISTRICT_CHOICES),
    "department": (
        "By department",
        "relevant_department__department_name",
        DEPARTMENT_NAME_CHOICES,
    ),
}


def solved_rate(received, solved):
    return round(solved * 100 / received) if received else 0


def status_counts(complains):
    counts = {status.value: Count("pk", filter=STATUS_FILTERS[status]) for status in ComplainStatus}
    return complains.aggregate(total=Count("pk"), **counts)


def group_counts(complains, *fields):
    solved = STATUS_FILTERS[ComplainStatus.SOLVED]

    return (
        complains.order_by()
        .values(*fields)
        .annotate(received=Count("pk"), solved=Count("pk", filter=solved))
    )


def series(rows, choices):
    return {
        "labels": [label for value, label in choices],
        "received": [rows.get(value, EMPTY_COUNTS)["received"] for value, label in choices],
        "solved": [rows.get(value, EMPTY_COUNTS)["solved"] for value, label in choices],
    }


def breakdown(complains, field, choices):
    rows = {row[field]: row for row in group_counts(complains, field)}
    return series(rows, choices)


def monthly_trend(complains):
    today = timezone.localdate()
    current = today.year * 12 + today.month - 1
    months = [
        today.replace(year=index // 12, month=index % 12 + 1, day=1)
        for index in range(current - TREND_MONTHS + 1, current + 1)
    ]

    recent = complains.filter(created_at__date__gte=months[0])
    grouped = group_counts(recent.annotate(month=TruncMonth("created_at")), "month")
    rows = {row["month"].date(): row for row in grouped}

    return series(rows, [(month, month.strftime("%b %Y")) for month in months])


def build_analytics(complains, *names):
    counts = status_counts(complains)
    breakdowns = []

    charts = {
        "trend": monthly_trend(complains),
        "status": {
            "labels": ComplainStatus.labels,
            "values": [counts[status] for status in ComplainStatus.values],
        },
    }

    for name in names:
        title, field, choices = BREAKDOWNS[name]
        charts[name] = breakdown(complains, field, choices)
        breakdowns.append({"name": name, "title": title})

    return {
        "counts": counts,
        "charts": charts,
        "breakdowns": breakdowns,
        "open": counts["total"] - counts["solved"],
        "solved_rate": solved_rate(counts["total"], counts["solved"]),
    }


def with_counts(items, complains, field, key):
    rows = {row[field]: row for row in group_counts(complains, field)}

    for item in items:
        row = rows.get(getattr(item, key), EMPTY_COUNTS)
        item.received = row["received"]
        item.solved = row["solved"]
        item.solved_rate = solved_rate(item.received, item.solved)

    return items
