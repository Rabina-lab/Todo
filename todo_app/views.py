from django.shortcuts import render
from todo_app.models import Todo

def todo_list(request):
    todos = Todo.objects.all()
    return render(
        request,
        "bootstrap/todo_list.html",
        {"todos": todos},
    ) 

from django.shortcuts import get_object_or_404, redirect, render
from .models import Todo

def todo_delete(request, id):
    todo = get_object_or_404(Todo, id=id)
    todo.delete()
    return redirect("/")


def todo_create(request):
    if request.method == "GET":
        return render(request, "bootstrap/todo_create.html")
    else:
        Todo.objects.create(title=request.POST.get("title", "").strip())
        return redirect("/")


def todo_update(request, id):
    todo = get_object_or_404(Todo, id=id)

    if request.method == "GET":
        return render(request, "bootstrap/todo_update.html", {"todo": todo})
    else:
        todo.title = request.POST.get("title", "").strip()
        todo.save()
        return redirect("/")
