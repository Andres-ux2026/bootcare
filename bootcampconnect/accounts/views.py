from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegisterForm, UserProfileForm
from .models import User


def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "¡Registro exitoso! Bienvenido a BootcampConnect.")
            return redirect("feed")
    else:
        form = UserRegisterForm()
    return render(request, "accounts/register.html", {"form": form})


@login_required
def profile(request, username):
    user = get_object_or_404(User, username=username)
    posts = user.posts.all()
    is_following = request.user.following.filter(id=user.id).exists()
    return render(request, "accounts/profile.html", {
        "profile_user": user,
        "posts": posts,
        "is_following": is_following,
    })


@login_required
def edit_profile(request):
    if request.method == "POST":
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Perfil actualizado.")
            return redirect("profile", username=request.user.username)
    else:
        form = UserProfileForm(instance=request.user)
    return render(request, "accounts/edit_profile.html", {"form": form})


@login_required
def follow(request, username):
    target = get_object_or_404(User, username=username)
    if target != request.user:
        if request.user.following.filter(id=target.id).exists():
            request.user.following.remove(target)
        else:
            request.user.following.add(target)
    return redirect("profile", username=username)


@login_required
def followers_list(request, username):
    user = get_object_or_404(User, username=username)
    followers = user.followers.all()
    return render(request, "accounts/followers_list.html", {
        "profile_user": user,
        "users": followers,
        "title": "Seguidores",
    })


@login_required
def following_list(request, username):
    user = get_object_or_404(User, username=username)
    following = user.following.all()
    return render(request, "accounts/followers_list.html", {
        "profile_user": user,
        "users": following,
        "title": "Seguidos",
    })
