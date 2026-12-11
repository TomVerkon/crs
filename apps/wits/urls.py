from django.urls import path

from . import views

app_name = "wits"

urlpatterns = [
    path("", views.home, name="home"),
    path("<int:pk>/delete/", views.delete, name="delete"),
]
