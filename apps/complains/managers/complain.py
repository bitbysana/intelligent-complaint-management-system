from django.db.models import Q, QuerySet

from shared.enums import ComplainStatus

IS_SOLVED = Q(agree_to_response=True)
IS_ANSWERED = Q(response_title__gt="")
IS_ASSIGNED = Q(relevant_department__isnull=False)

STATUS_FILTERS = {
    ComplainStatus.AWAITING: ~IS_SOLVED & ~IS_ANSWERED & ~IS_ASSIGNED,
    ComplainStatus.PENDING: ~IS_SOLVED & ~IS_ANSWERED & IS_ASSIGNED,
    ComplainStatus.RESPONDED: ~IS_SOLVED & IS_ANSWERED,
    ComplainStatus.SOLVED: IS_SOLVED,
}


class ComplainQuerySet(QuerySet):
    def posts(self):
        return self.filter(is_complain=False)

    def complains(self):
        return self.filter(is_complain=True)

    def in_area(self, area):
        return self.filter(**area)

    def with_status(self, status):
        return self.filter(STATUS_FILTERS[status])

    def search(self, query):
        return self.filter(
            Q(post_id__icontains=query)
            | Q(complain_id__icontains=query)
            | Q(complain_title__icontains=query)
            | Q(author__email__icontains=query)
        )
