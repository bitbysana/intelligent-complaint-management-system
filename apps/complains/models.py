from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _

from .managers import ComplainQuerySet
from shared.enums import ComplainStatus
from constants import (
    COUNTRY_CHOICES,
    DISTRICT_CHOICES,
    DIVISION_CHOICES,
    PRIORITY_CHOICES,
    PROVINCE_CHOICES,
    HEAD_RANK_CHOICES,
    COMPLAIN_TYPE_CHOICES,
    DEPARTMENT_NAME_CHOICES,
    DEPARTMENT_TYPE_CHOICES,
)


class RelevantDepartment(models.Model):
    country = models.CharField(max_length=100, choices=COUNTRY_CHOICES)
    division = models.CharField(max_length=100, choices=DIVISION_CHOICES)
    province = models.CharField(max_length=100, choices=PROVINCE_CHOICES)
    district = models.CharField(max_length=100, choices=DISTRICT_CHOICES)

    department_name = models.CharField(max_length=100, choices=DEPARTMENT_NAME_CHOICES)
    department_type = models.CharField(max_length=100, choices=DEPARTMENT_TYPE_CHOICES)

    no_of_complains_received = models.PositiveIntegerField(default=0)
    no_of_complains_solved = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.department_name} - {self.district}"

    @property
    def area(self):
        return {
            "country": self.country,
            "division": self.division,
            "province": self.province,
            "district": self.district,
        }


class Complain(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="complains",
        verbose_name=_("Author"),
    )

    complain_id = models.CharField(max_length=50, unique=True, null=True, blank=True)
    post_id = models.CharField(max_length=50, unique=True, null=True, blank=True)

    relevant_department = models.ForeignKey(
        RelevantDepartment,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="relevent_department_complains",
    )

    response_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="complain_responses",
        verbose_name=_("Response By (Department User)"),
    )
    response_at = models.DateTimeField(auto_now=True)
    response_picture = models.ImageField(upload_to="complains/responses/", null=True, blank=True)
    response_title = models.CharField(max_length=255, null=True, blank=True)

    agree_to_response = models.BooleanField(default=False)

    is_complain = models.BooleanField(default=False)

    country = models.CharField(max_length=100, choices=COUNTRY_CHOICES)
    division = models.CharField(max_length=100, choices=DIVISION_CHOICES)
    province = models.CharField(max_length=100, choices=PROVINCE_CHOICES)
    district = models.CharField(max_length=100, choices=DISTRICT_CHOICES)

    address = models.TextField()

    complain_type = models.CharField(max_length=200, choices=COMPLAIN_TYPE_CHOICES)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES)

    complain_title = models.CharField(max_length=255)
    complain_description = models.TextField()

    complain_image = models.ImageField(upload_to="complains/images/", null=True, blank=True)

    objects = ComplainQuerySet.as_manager()

    def __str__(self):
        return f"{self.complain_title} - {self.complain_id or self.post_id}"

    @property
    def status(self):
        if self.agree_to_response:
            return ComplainStatus.SOLVED
        if self.response_title:
            return ComplainStatus.RESPONDED
        if self.relevant_department_id:
            return ComplainStatus.PENDING
        return ComplainStatus.AWAITING

    @property
    def area(self):
        return {
            "country": self.country,
            "division": self.division,
            "province": self.province,
            "district": self.district,
        }


class DistrictLevel(models.Model):
    country = models.CharField(max_length=100, choices=COUNTRY_CHOICES)
    division = models.CharField(max_length=100, choices=DIVISION_CHOICES)
    province = models.CharField(max_length=100, choices=PROVINCE_CHOICES)
    district = models.CharField(max_length=100, choices=DISTRICT_CHOICES)

    head_rank = models.CharField(max_length=50, choices=HEAD_RANK_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.head_rank} - {self.district}"

    @property
    def area(self):
        return {
            "country": self.country,
            "division": self.division,
            "province": self.province,
            "district": self.district,
        }


class ProvencialLevel(models.Model):
    country = models.CharField(max_length=100, choices=COUNTRY_CHOICES)
    division = models.CharField(max_length=100, choices=DIVISION_CHOICES)
    province = models.CharField(max_length=100, choices=PROVINCE_CHOICES)
    head_rank = models.CharField(max_length=50, choices=HEAD_RANK_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.head_rank} - {self.province}"

    @property
    def area(self):
        return {
            "country": self.country,
            "division": self.division,
            "province": self.province,
        }
