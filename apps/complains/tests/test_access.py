from ..models import RelevantDepartment
from .base import FAISALABAD, ComplainTestCase


class AccessTests(ComplainTestCase):
    def setUp(self):
        super().setUp()
        self.citizen = self.make_citizen()
        self.water = self.make_department()
        self.complain = self.make_complain(self.citizen, relevant_department=self.water.department)

    def test_visitors_are_sent_to_the_right_login(self):
        pages = {
            "my_complains": "login_user",
            "dashboard_admin": "login_admin",
            "signup_step2_district": "login_district",
            "relevent_department_complains": "login_relevent_department",
        }

        for page, login in pages.items():
            with self.subTest(page):
                url = self.url(page)
                self.assertRedirects(self.client.get(url), f"{self.url(login)}?next={url}")

    def test_wrong_roles_return_to_their_own_dashboard(self):
        self.sign_in(self.citizen)

        for name in ("dashboard_admin", "relevent_department_complains", "signup_step2_provencial"):
            with self.subTest(name):
                self.assertRedirects(self.client.get(self.url(name)), self.url("dashboard_user"))

    def test_account_without_a_role_has_no_dashboard(self):
        self.sign_in(self.make_user("nobody@example.com"))
        response = self.client.get(self.url("dashboard"), follow=True)

        self.assertContains(response, "No access to dashboard!")

    def test_complaints_stay_private(self):
        stranger = self.make_citizen("stranger@example.com")
        electricity = self.make_department("power@example.com", name="electricity")
        reference = self.complain.complain_id

        self.sign_in(stranger)
        page = self.client.get(self.url("user_complain_detail", reference))
        self.assertEqual(page.status_code, 404)

        self.sign_in(electricity)
        page = self.client.get(self.url("relevent_department_complain_detail", reference))
        self.assertEqual(page.status_code, 404)

    def test_department_user_without_details_sees_no_complaints(self):
        self.make_complain(self.citizen, "unassigned")
        self.sign_in(self.make_user("new@example.com", is_relevant_department=True))
        details = self.url("signup_step2_relevent_department")

        response = self.client.get(self.url("relevent_department_complains"))
        self.assertRedirects(response, details)

        response = self.client.get(self.url("relevent_department_complain_detail", "unassigned"))
        self.assertRedirects(response, details)

    def test_district_officers_only_open_their_departments(self):
        self.make_department("far@example.com", FAISALABAD)
        near, far = RelevantDepartment.objects.order_by("pk")
        self.sign_in(self.make_district())

        page = self.client.get(self.url("dashboard"))
        self.assertEqual([item.received for item in page.context["departments"]], [1])

        page = self.client.get(self.url("relevent_department_detail", near.pk))
        self.assertEqual(page.status_code, 200)

        page = self.client.get(self.url("relevent_department_detail", far.pk))
        self.assertEqual(page.status_code, 404)

    def test_provincial_officers_open_their_districts(self):
        district = self.make_district().district_level
        self.sign_in(self.make_provencial())

        page = self.client.get(self.url("dashboard"))
        self.assertEqual([item.received for item in page.context["districts"]], [1])

        page = self.client.get(self.url("district_detail", district.pk))
        self.assertContains(page, "Water")


class AnalyticsTests(ComplainTestCase):
    def test_dashboard_counts_come_from_the_database(self):
        citizen = self.make_citizen()
        department = self.make_department().department
        answered = {"relevant_department": department, "response_title": "Done"}

        self.make_complain(citizen, "one")
        self.make_complain(citizen, "two", relevant_department=department, priority="low")
        self.make_complain(citizen, "three", **answered)
        self.make_complain(citizen, "four", agree_to_response=True, **answered)

        self.sign_in(citizen)
        analytics = self.client.get(self.url("dashboard_user")).context["analytics"]

        self.assertEqual(analytics["open"], 3)
        self.assertEqual(analytics["solved_rate"], 25)
        self.assertEqual(analytics["charts"]["status"]["values"], [1, 1, 1, 1])
        self.assertEqual(analytics["charts"]["trend"]["received"][-1], 4)
        self.assertEqual(analytics["charts"]["trend"]["solved"][-1], 1)
        self.assertEqual(analytics["charts"]["priority"]["received"], [1, 0, 3])
