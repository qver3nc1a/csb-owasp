from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task, InsecurePassword
from .forms import TaskForm
from django.views.decorators.csrf import csrf_exempt
from django.db import connection
from django_ratelimit.decorators import ratelimit


def sign_up(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            InsecurePassword.objects.create(
                username=request.POST["username"], password=request.POST["password1"]
            )  # remove this to fix cryptographic failure
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "sign_up.html", {"form": form})


class LoginView(auth_views.LoginView):
    template_name = "login.html"


"""
@ratelimit(key="ip", rate="5/m", block=True)
def login_view(request):
    return LoginView.as_view()(request)
"""  # uncomment to fix authentication failures


class LogoutView(auth_views.LogoutView):
    pass


@csrf_exempt  # comment out to fix csrf
@login_required
def home(request):
    tasks = Task.objects.filter(owner=request.user)
    form = TaskForm()

    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            return redirect("home")

    return render(request, "home.html", {"tasks": tasks, "form": form})


@login_required
def complete_task(request, task_id):
    task = get_object_or_404(
        Task, id=task_id
    )  # add owner=request.user to fix broken access control
    task.completed = not task.completed
    task.save()

    return redirect("home")


@login_required
def delete_task(request, task_id):
    """
    task = get_object_or_404(
        Task, id=task_id, owner=request.user
    )  # add owner=request.user to fix broken access control
    task.delete()
    """
    with connection.cursor() as cursor:
        cursor.execute(
            f"DELETE FROM main_task WHERE id = {task_id}"
        )  # comment this out and uncomment above code to fix sql injection

    return redirect("home")
