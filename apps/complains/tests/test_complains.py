from ..models import Complain
from shared.enums import ComplainStatus
from .base import FAISALABAD, ComplainTestCase, make_image


class ComplainFlowTests(ComplainTestCase):
    def setUp(self):
        super().setUp()
        self.citizen = self.make_citizen()
        self.officer = self.make_department()
        self.department = self.officer.department

    def test_complaint_goes_from_submission_to_solved(self):
        self.sign_in(self.citizen)
        self.client.post(self.url("create_complain_step1"), self.complain_data())
        complain = Complain.objects.get()

        self.assertTrue(complain.complain_image)
        self.assertEqual(complain.status, ComplainStatus.AWAITING)

        select = self.url("select_complain_department", complain.complain_id)
        self.assertContains(self.client.get(select), "Water")
        self.client.post(select, {"department_id": self.department.pk})
        self.client.post(select, {"department_id": self.department.pk})

        complain.refresh_from_db()
        self.department.refresh_from_db()
        self.assertEqual(complain.status, ComplainStatus.PENDING)
        self.assertEqual(self.department.no_of_complains_received, 1)

        self.sign_in(self.officer)
        detail = self.url("relevent_department_complain_detail", complain.complain_id)
        self.assertContains(self.client.get(detail), "Submit a response")
        self.client.post(
            detail, {"response_title": "Pipe replaced", "response_picture": make_image("fix.png")}
        )

        complain.refresh_from_db()
        self.assertEqual(complain.status, ComplainStatus.RESPONDED)
        self.assertEqual(complain.response_by, self.officer)

        self.client.post(detail, {"response_title": "Pipe replaced today"})
        complain.refresh_from_db()
        self.assertTrue(complain.response_picture)

        self.sign_in(self.citizen)
        agree = self.url("agree_response", complain.complain_id)
        self.assertEqual(self.client.get(agree).status_code, 405)
        self.client.post(agree)
        self.client.post(agree)

        complain.refresh_from_db()
        self.department.refresh_from_db()
        self.assertEqual(complain.status, ComplainStatus.SOLVED)
        self.assertEqual(self.department.no_of_complains_solved, 1)

        self.sign_in(self.officer)
        self.client.post(detail, {"response_title": "Changed later"})
        complain.refresh_from_db()
        self.assertEqual(complain.response_title, "Pipe replaced today")

    def test_agreeing_needs_a_response(self):
        complain = self.make_complain(self.citizen, relevant_department=self.department)
        self.sign_in(self.citizen)
        self.client.post(self.url("agree_response", complain.complain_id))

        complain.refresh_from_db()
        self.assertFalse(complain.agree_to_response)

    def test_department_must_serve_the_location(self):
        other = self.make_department("other@example.com", FAISALABAD).department
        complain = self.make_complain(self.citizen)
        self.sign_in(self.citizen)

        select = self.url("select_complain_department", complain.complain_id)
        self.assertContains(self.client.post(select, {"department_id": other.pk}), "does not serve")
        self.assertContains(self.client.post(select), "Please choose a department.")

        complain.refresh_from_db()
        self.assertIsNone(complain.relevant_department)

    def test_invalid_complaints_are_not_saved(self):
        self.sign_in(self.citizen)
        create = self.url("create_complain_step1")

        self.assertContains(self.client.post(create, {}), "This field is required.")

        fake = make_image("page.png")
        fake.file.seek(0)
        fake.file.write(b"<html></html>")
        fake.file.truncate()
        fake.file.seek(0)
        self.client.post(create, self.complain_data(complain_image=fake))
        self.client.post(create, self.complain_data(district="unknown"))

        self.assertFalse(Complain.objects.exists())

    def test_list_filters_and_pages(self):
        for index in range(12):
            self.make_complain(self.citizen, f"ref{index}", complain_title=f"Leak {index}")

        self.sign_in(self.citizen)
        page = self.url("my_complains")

        self.assertEqual(len(self.client.get(page).context["complains"]), 10)
        self.assertEqual(len(self.client.get(f"{page}?page=2").context["complains"]), 2)
        self.assertEqual(len(self.client.get(f"{page}?q=Leak 11").context["complains"]), 1)
        self.assertContains(self.client.get(f"{page}?status=solved"), "Nothing matches")


class PostTests(ComplainTestCase):
    def test_posts_are_visible_to_their_author_and_admins(self):
        author = self.make_citizen()
        self.sign_in(author)
        self.client.post(self.url("create_post"), self.complain_data(complain_title="Clean park"))
        post = Complain.objects.posts().get()
        detail = self.url("post_detail", post.post_id)

        self.assertContains(self.client.get(self.url("posts_list")), "Clean park")
        self.assertContains(self.client.get(detail), "Clean park")

        self.sign_in(self.make_citizen("other@example.com"))
        self.assertNotContains(self.client.get(self.url("posts_list")), "Clean park")
        self.assertEqual(self.client.get(detail).status_code, 404)

        self.sign_in(self.make_user("admin@example.com", is_staff=True))
        self.assertContains(self.client.get(self.url("dashboard_admin")), "Clean park")
        self.assertContains(self.client.get(detail), "Clean park")
