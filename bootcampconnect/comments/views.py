from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from posts.models import Post
from .models import Comment


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    text = request.POST.get("text", "").strip()
    if text:
        Comment.objects.create(post=post, user=request.user, text=text)
    else:
        messages.error(request, "El comentario no puede estar vacío.")
    return redirect(request.META.get("HTTP_REFERER", "feed"))


@login_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id, user=request.user)
    comment.delete()
    return redirect(request.META.get("HTTP_REFERER", "feed"))
