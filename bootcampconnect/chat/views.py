from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.db.models import Q
from .models import ChatMessage

User = get_user_model()


@login_required
def chat_list(request):
    messages_sent = ChatMessage.objects.filter(sender=request.user).values_list("receiver", flat=True)
    messages_received = ChatMessage.objects.filter(receiver=request.user).values_list("sender", flat=True)
    chat_user_ids = set(list(messages_sent) + list(messages_received))
    chat_users = User.objects.filter(id__in=chat_user_ids)
    return render(request, "chat/list.html", {"chat_users": chat_users})


@login_required
def conversation(request, username):
    other_user = get_object_or_404(User, username=username)
    messages_qs = ChatMessage.objects.filter(
        Q(sender=request.user, receiver=other_user) |
        Q(sender=other_user, receiver=request.user)
    ).select_related("sender", "receiver")

    ChatMessage.objects.filter(
        sender=other_user, receiver=request.user, is_read=False
    ).update(is_read=True)

    if request.method == "POST":
        text = request.POST.get("message", "").strip()
        if text:
            ChatMessage.objects.create(
                sender=request.user,
                receiver=other_user,
                message=text,
            )
            return redirect("conversation", username=username)

    return render(request, "chat/conversation.html", {
        "other_user": other_user,
        "messages": messages_qs,
    })
