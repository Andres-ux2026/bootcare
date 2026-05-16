from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import AnonymousConfession, AnonymousComment


@login_required
def confessions_list(request):
    confessions = AnonymousConfession.objects.prefetch_related("likes", "comments").all()
    return render(request, "confessions/list.html", {"confessions": confessions})


@login_required
def create_confession(request):
    if request.method == "POST":
        content = request.POST.get("content", "").strip()
        if content:
            AnonymousConfession.objects.create(user=request.user, content=content)
            messages.success(request, "Confesión publicada anónimamente.")
            return redirect("confessions")
        else:
            messages.error(request, "El contenido no puede estar vacío.")
    return redirect("confessions")


@login_required
def like_confession(request, confession_id):
    confession = get_object_or_404(AnonymousConfession, id=confession_id)
    if request.user in confession.likes.all():
        confession.likes.remove(request.user)
    else:
        confession.likes.add(request.user)
    return redirect(request.META.get("HTTP_REFERER", "confessions"))


@login_required
def add_comment(request, confession_id):
    confession = get_object_or_404(AnonymousConfession, id=confession_id)
    text = request.POST.get("text", "").strip()
    if text:
        AnonymousComment.objects.create(confession=confession, text=text)
    return redirect(request.META.get("HTTP_REFERER", "confessions"))
