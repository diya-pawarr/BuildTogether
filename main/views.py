from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import *


def home(request):
    projects = Project.objects.all().order_by("-created_at")
    return render(request, "home.html", {"projects": projects})


@login_required
def dashboard(request):
    my_projects = Project.objects.filter(owner=request.user)
    return render(request, "dashboard.html", {"my_projects": my_projects})


@login_required
def send_request(request, project_id):
    project = Project.objects.get(id=project_id)
    CollaborationRequest.objects.create(
        project=project,
        sender=request.user
    )
    return redirect("home")


# MEMBERS PAGE
def members(request):
    users = User.objects.all()
    return render(request, "members.html", {"users": users})


# PROFILE PAGE
def profile(request, username):
    user = User.objects.get(username=username)
    profile = Profile.objects.get(user=user)
    projects = Project.objects.filter(owner=user)

    return render(request, "profile.html", {
        "profile_user": user,
        "profile": profile,
        "projects": projects
    })