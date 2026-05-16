from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post


@login_required
def feed(request):
    following = request.user.following.all()
    posts = Post.objects.filter(user__in=following).select_related("user").prefetch_related("likes", "comments")
    if request.method == "POST":
        image = request.FILES.get("image")
        caption = request.POST.get("caption", "")
        if image:
            Post.objects.create(user=request.user, image=image, caption=caption)
            messages.success(request, "Publicación creada.")
            return redirect("feed")
    return render(request, "posts/feed.html", {"posts": posts})


@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect(request.META.get("HTTP_REFERER", "feed"))


@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)
    post.delete()
    messages.success(request, "Publicación eliminada.")
    return redirect("feed")
