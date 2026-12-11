from django.test import SimpleTestCase
from django.urls import resolve, reverse

from . import views


class HomeViewTests(SimpleTestCase):
    def test_url_reverses_to_wits_root(self):
        self.assertEqual(reverse("home"), "/wits/")

    def test_url_resolves_to_home_view(self):
        self.assertEqual(resolve("/wits/").func, views.home)

    def test_renders_with_layout_and_cotton_ui(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "wits/home.html")
        self.assertContains(response, "Hello, World from wits!")
        self.assertContains(response, "<title>wits</title>", html=True)
