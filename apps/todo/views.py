from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Todo


def index(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        if title:
            Todo.objects.create(title=title)
        return redirect("todo:index")
    return render(request, "todo/index.html", {"todos": Todo.objects.all()})


@require_POST
def toggle(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.done = not todo.done
    todo.save(update_fields=["done"])
    return redirect("todo:index")


@require_POST
def delete(request, pk):
    get_object_or_404(Todo, pk=pk).delete()
    return redirect("todo:index")
