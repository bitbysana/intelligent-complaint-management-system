from apps.core.models import User
from .base import LAHORE, PASSWORD, PROVINCE, ComplainTestCase

ACCOUNT = {
    "first_name": "Sara",
    "last_name": "Khan",
    "password": PASSWORD,
    "email": "sara@example.com",
}


class SignupTests(ComplainTestCase):
    def test_user_signup_saves_the_name_and_opens_the_dashboard(self):
        response = self.client.post(self.url("signup_user"), ACCOUNT, follow=True)
        user = User.objects.get(email="sara@example.com")

        self.assertRedirects(response, self.url("dashboard_user"))
        self.assertEqual(user.get_full_name(), "Sara Khan")
        self.assertTrue(user.is_user)

    def test_officer_signups_need_a_second_step(self):
        cases = (
            (
                "signup_relevent_department",
                "signup_step2_relevent_department",
                {**LAHORE, "department_name": "water", "department_type": "govt"},
                "department",
            ),
            (
                "signup_district",
                "signup_step2_district",
                {**LAHORE, "head_rank": "manager"},
                "district_level",
            ),
            (
                "signup_provencial",
                "signup_step2_provencial",
                {**PROVINCE, "head_rank": "head"},
                "provencial_level",
            ),
        )

        for signup, details, data, profile in cases:
            with self.subTest(signup):
                email = f"{profile}@example.com"
                response = self.client.post(self.url(signup), {**ACCOUNT, "email": email})
                self.assertRedirects(response, self.url(details))

                self.assertRedirects(self.client.get(self.url("dashboard")), self.url(details))

                response = self.client.post(self.url(details), data)
                self.assertRedirects(response, self.url("dashboard"))
                self.assertIsNotNone(getattr(User.objects.get(email=email), profile))

                response = self.client.post(self.url(details), data)
                self.assertRedirects(response, self.url("dashboard"))
                self.assertEqual(User._meta.get_field(profile).related_model.objects.count(), 1)

                self.client.post(self.url("logout"))

    def test_duplicate_email_is_refused(self):
        self.make_citizen("sara@example.com")
        response = self.client.post(
            self.url("signup_user"), {**ACCOUNT, "email": "Sara@example.com"}
        )

        self.assertContains(response, "Email already exists!")
        self.assertEqual(User.objects.count(), 1)

    def test_missing_fields_show_errors(self):
        for name in ("signup_user", "login_user", "login_admin"):
            with self.subTest(name):
                response = self.client.post(self.url(name), {})
                self.assertContains(response, "This field is required.")


class LoginTests(ComplainTestCase):
    def test_every_role_signs_in_on_its_own_page_only(self):
        self.make_citizen()
        self.make_department()
        self.make_district()
        self.make_provencial()
        self.make_user("admin@example.com", is_staff=True)

        accounts = {
            "login_user": ("citizen@example.com", "dashboard_user"),
            "login_relevent_department": ("water@example.com", "dashboard"),
            "login_district": ("district@example.com", "dashboard"),
            "login_provencial": ("province@example.com", "dashboard"),
            "login_admin": ("admin@example.com", "dashboard_admin"),
        }

        for page in accounts:
            for owner, (email, home) in accounts.items():
                with self.subTest(page=page, email=email):
                    response = self.client.post(
                        self.url(page), {"email": email, "password": PASSWORD}
                    )

                    if page == owner:
                        self.assertRedirects(response, self.url(home))
                        self.client.post(self.url("logout"))
                    else:
                        self.assertContains(response, "Invalid credentials")

    def test_login_follows_safe_next_urls_only(self):
        self.make_citizen()
        data = {"email": "citizen@example.com", "password": PASSWORD}

        response = self.client.post(f"{self.url('login_user')}?next=/complains/my/", data)
        self.assertRedirects(response, self.url("my_complains"))
        self.client.post(self.url("logout"))

        response = self.client.post(f"{self.url('login_user')}?next=https://example.org/", data)
        self.assertRedirects(response, self.url("dashboard_user"))

    def test_logout_needs_post(self):
        self.sign_in(self.make_citizen())

        self.assertEqual(self.client.get(self.url("logout")).status_code, 405)
        self.assertRedirects(self.client.post(self.url("logout")), "/")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_forms_are_protected_against_csrf(self):
        client = self.client_class(enforce_csrf_checks=True)

        for name in ("login_user", "login_relevent_department", "login_district", "signup_user"):
            with self.subTest(name):
                self.assertEqual(client.post(self.url(name), ACCOUNT).status_code, 403)
