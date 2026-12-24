import uuid
from django.db.models import F
from django.db import transaction
from django.utils import timezone

from shared.enums import ComplainStatus
from ..models import Complain, RelevantDepartment


def generate_reference():
    return uuid.uuid4().hex[:10]


def submit_complain(form, author):
    form.instance.author = author
    form.instance.is_complain = True
    form.instance.complain_id = generate_reference()
    return form.save()


def submit_post(form, author):
    form.instance.author = author
    form.instance.is_complain = False
    form.instance.post_id = generate_reference()
    return form.save()


@transaction.atomic
def assign_department(complain, department):
    assigned = (
        Complain.objects.filter(pk=complain.pk)
        .with_status(ComplainStatus.AWAITING)
        .update(relevant_department=department, updated_at=timezone.now())
    )

    if assigned:
        RelevantDepartment.objects.filter(pk=department.pk).update(
            no_of_complains_received=F("no_of_complains_received") + 1
        )

    return bool(assigned)


def submit_response(form, officer):
    complain = form.save(commit=False)
    complain.response_by = officer
    complain.save(
        update_fields=[
            "updated_at",
            "response_by",
            "response_at",
            "response_title",
            "response_picture",
        ]
    )
    return complain


@transaction.atomic
def confirm_response(complain):
    confirmed = (
        Complain.objects.filter(pk=complain.pk)
        .with_status(ComplainStatus.RESPONDED)
        .update(agree_to_response=True, updated_at=timezone.now())
    )

    if confirmed:
        RelevantDepartment.objects.filter(pk=complain.relevant_department_id).update(
            no_of_complains_solved=F("no_of_complains_solved") + 1
        )

    return bool(confirmed)
