import re
from django.core import mail
from django.test import TestCase

from apps.core.models import User
from apps.notifications.models import EmailNotification

PASSWORD = "Str0ng-pass-word"


class AccountApiTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("api@example.com", PASSWORD, first_name="Ali")

    def post(self, name, **data):
        return self.client.post(f"/api/core/{name}/", data, content_type="application/json")

    def test_signup_with_required_fields_only(self):
        response = self.post("users", email="new@example.com", password=PASSWORD)

        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.get(email="new@example.com").check_password(PASSWORD))

    def test_login_and_current_user(self):
        tokens = self.post("login", email="api@example.com", password=PASSWORD).json()
        headers = {"Authorization": f"Bearer {tokens['access']}"}

        self.assertEqual(self.client.get("/api/core/me/").status_code, 401)
        self.assertEqual(
            self.client.get("/api/core/me/", headers=headers).json()["email"], "api@example.com"
        )

    def test_password_reset(self):
        self.assertEqual(self.post("forgot-password", email="api@example.com").status_code, 200)
        self.assertTrue(EmailNotification.objects.get().delivered)

        html = mail.outbox[0].alternatives[0][0]
        uid, token = re.search(r"uid=([\w-]+)&token=([\w-]+)", html).groups()
        password = "An0ther-pass-word"

        response = self.post(
            "reset-password-confirm",
            uid=uid,
            token=token,
            new_password=password,
            confirm_password=password,
        )
        self.assertEqual(response.status_code, 200)

        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password(password))
