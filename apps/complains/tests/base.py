import tempfile
from PIL import Image
from io import BytesIO
from django.urls import reverse
from django.test import TestCase, override_settings
from django.core.files.uploadedfile import SimpleUploadedFile

from apps.core.models import User
from ..models import Complain, DistrictLevel, ProvencialLevel, RelevantDepartment

PASSWORD = "Str0ng-pass-word"

LAHORE = {
    "country": "pakistan",
    "division": "lahore",
    "province": "punjab",
    "district": "lahore",
}

FAISALABAD = {**LAHORE, "district": "faisalabad"}

PROVINCE = {name: LAHORE[name] for name in ("country", "division", "province")}


def make_image(name="photo.png"):
    buffer = BytesIO()
    Image.new("RGB", (4, 4), "white").save(buffer, "PNG")
    return SimpleUploadedFile(name, buffer.getvalue(), "image/png")


class ComplainTestCase(TestCase):
    def setUp(self):
        media = tempfile.TemporaryDirectory()
        self.addCleanup(media.cleanup)
        settings = override_settings(MEDIA_ROOT=media.name)
        settings.enable()
        self.addCleanup(settings.disable)

    def url(self, name, *args):
        return reverse(f"complains:{name}", args=args)

    def sign_in(self, user):
        self.client.force_login(user, backend="django.contrib.auth.backends.ModelBackend")

    def make_user(self, email, **kwargs):
        return User.objects.create_user(email, PASSWORD, **kwargs)

    def make_citizen(self, email="citizen@example.com"):
        return self.make_user(email, is_user=True)

    def make_department(self, email="water@example.com", area=LAHORE, name="water"):
        department = RelevantDepartment.objects.create(
            department_name=name, department_type="govt", **area
        )
        return self.make_user(email, is_relevant_department=True, department=department)

    def make_district(self, email="district@example.com", area=LAHORE):
        level = DistrictLevel.objects.create(head_rank="manager", **area)
        return self.make_user(email, is_district_level=True, district_level=level)

    def make_provencial(self, email="province@example.com"):
        level = ProvencialLevel.objects.create(head_rank="head", **PROVINCE)
        return self.make_user(email, is_provencial_level=True, provencial_level=level)

    def make_complain(self, author, reference="abc1234567", area=LAHORE, **kwargs):
        values = {
            "priority": "high",
            "address": "12 Mall Road",
            "complain_type": "water_issue",
            "complain_title": "Broken pipe",
            "complain_description": "Water on the street.",
        }
        return Complain.objects.create(
            author=author, is_complain=True, complain_id=reference, **{**values, **area, **kwargs}
        )

    def complain_data(self, **kwargs):
        return {
            **LAHORE,
            "priority": "high",
            "address": "12 Mall Road",
            "complain_type": "water_issue",
            "complain_title": "Broken pipe",
            "complain_description": "Water on the street.",
            "complain_image": make_image(),
            **kwargs,
        }
