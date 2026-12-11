from django.shortcuts import render


def home(request):
    return render(request, "wits/home.html")


# Create your views here.
