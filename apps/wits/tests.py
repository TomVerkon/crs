from django.test import TestCase
from django.urls import resolve, reverse

from . import views
from .models import Wits


class HomeViewTests(TestCase):
    def test_url_reverses_to_wits_root(self):
        self.assertEqual(reverse("wits:home"), "/wits/")

    def test_url_resolves_to_home_view(self):
        self.assertEqual(resolve("/wits/").func, views.home)

    def test_lists_wits_with_layout(self):
        Wits.objects.create(title="Dry one", channel="#general")
        response = self.client.get(reverse("wits:home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "wits/home.html")
        self.assertContains(response, "Dry one")
        self.assertContains(response, "#general")
        self.assertContains(response, "<title>Wits</title>", html=True)

    def test_empty_state(self):
        response = self.client.get(reverse("wits:home"))
        self.assertContains(response, "No wits yet.")

    def test_add_creates_wit(self):
        response = self.client.post(
            reverse("wits:home"), {"title": " Pun ", "channel": " #random "}
        )
        self.assertRedirects(response, reverse("wits:home"))
        wit = Wits.objects.get()
        self.assertEqual((wit.title, wit.channel), ("Pun", "#random"))

    def test_add_requires_title_and_channel(self):
        self.client.post(reverse("wits:home"), {"title": "x", "channel": "  "})
        self.client.post(reverse("wits:home"), {"title": "", "channel": "y"})
        self.assertFalse(Wits.objects.exists())

    def test_delete_removes_wit(self):
        wit = Wits.objects.create(title="x", channel="y")
        self.client.post(reverse("wits:delete", args=[wit.pk]))
        self.assertFalse(Wits.objects.exists())

    def test_delete_requires_post(self):
        wit = Wits.objects.create(title="x", channel="y")
        response = self.client.get(reverse("wits:delete", args=[wit.pk]))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(Wits.objects.exists())
