from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Wits


def home(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        channel = request.POST.get("channel", "").strip()
        if title and channel:
            Wits.objects.create(title=title, channel=channel)
        return redirect("wits:home")
    return render(request, "wits/home.html", {"wits": Wits.objects.all()})


@require_POST
def delete(request, pk):
    get_object_or_404(Wits, pk=pk).delete()
    return redirect("wits:home")
