from django.test import TestCase


class ProjectUrlTests(TestCase):
    def test_admin_redirects_anonymous_to_login(self):
        response = self.client.get("/admin/")
        self.assertRedirects(
            response, "/admin/login/?next=/admin/", fetch_redirect_response=False
        )

    def test_root_has_no_route(self):
        self.assertEqual(self.client.get("/").status_code, 404)
