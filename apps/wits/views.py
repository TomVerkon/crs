from django.http import HttpResponse


def home(request):
    return HttpResponse("Hello, World from wits!")


# Create your views here.
