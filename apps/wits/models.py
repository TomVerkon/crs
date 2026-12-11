from django.db import models


class Wits(models.Model):
    title = models.CharField(max_length=200)
    channel = models.CharField(max_length=200)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["title", "-created"]

    def __str__(self):
        return self.title
