from django.test import TestCase
from django.urls import reverse

from .models import Todo


class TodoViewTests(TestCase):
    def test_index_lists_todos(self):
        Todo.objects.create(title="Buy milk")
        response = self.client.get(reverse("todo:index"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "todo/index.html")
        self.assertContains(response, "Buy milk")

    def test_index_empty_state(self):
        response = self.client.get(reverse("todo:index"))
        self.assertContains(response, "Nothing to do.")

    def test_add_creates_todo(self):
        response = self.client.post(reverse("todo:index"), {"title": "  Walk dog "})
        self.assertRedirects(response, reverse("todo:index"))
        self.assertEqual(Todo.objects.get().title, "Walk dog")

    def test_add_blank_title_is_ignored(self):
        self.client.post(reverse("todo:index"), {"title": "   "})
        self.assertFalse(Todo.objects.exists())

    def test_toggle_flips_done(self):
        todo = Todo.objects.create(title="x")
        self.client.post(reverse("todo:toggle", args=[todo.pk]))
        todo.refresh_from_db()
        self.assertTrue(todo.done)
        self.client.post(reverse("todo:toggle", args=[todo.pk]))
        todo.refresh_from_db()
        self.assertFalse(todo.done)

    def test_delete_removes_todo(self):
        todo = Todo.objects.create(title="x")
        self.client.post(reverse("todo:delete", args=[todo.pk]))
        self.assertFalse(Todo.objects.exists())

    def test_toggle_and_delete_require_post(self):
        todo = Todo.objects.create(title="x")
        for name in ("todo:toggle", "todo:delete"):
            response = self.client.get(reverse(name, args=[todo.pk]))
            self.assertEqual(response.status_code, 405)
        self.assertTrue(Todo.objects.exists())
