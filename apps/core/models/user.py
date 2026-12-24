from __future__ import unicode_literals

from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import PermissionsMixin
from django.contrib.auth.base_user import AbstractBaseUser
from phonenumber_field.modelfields import PhoneNumberField

from ..managers import UserManager
from apps.complains.models import RelevantDepartment


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(_("email address"), unique=True)
    first_name = models.CharField(_("first name"), max_length=30, blank=True)
    last_name = models.CharField(_("last name"), max_length=30, blank=True)
    contact_number = PhoneNumberField(unique=True, region="PK", null=True, blank=True)
    username = models.CharField(_("username"), max_length=30, blank=True)
    date_joined = models.DateTimeField(_("date joined"), auto_now_add=True)
    is_active = models.BooleanField(_("active"), default=True)
    is_staff = models.BooleanField(blank=False, default=False)
    is_user = models.BooleanField(blank=False, default=False)
    is_relevant_department = models.BooleanField(default=False)
    is_district_level = models.BooleanField(default=False)
    is_provencial_level = models.BooleanField(default=False)
    avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    department = models.ForeignKey(
        RelevantDepartment, on_delete=models.SET_NULL, null=True, blank=True, related_name="users"
    )
    district_level = models.ForeignKey(
        "complains.DistrictLevel",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    provencial_level = models.ForeignKey(
        "complains.ProvencialLevel",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = _("user")
        verbose_name_plural = _("users")

    def get_full_name(self):
        full_name = "%s %s" % (self.first_name, self.last_name)
        return full_name.strip()

    def get_short_name(self):
        return self.first_name
