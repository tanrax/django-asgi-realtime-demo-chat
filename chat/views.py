from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import Http404
from django.shortcuts import get_object_or_404, render

from .realtime import ROOMS


def render_chat(request, title, topic):
    return render(
        request,
        "chat/index.html",
        {
            "title": title,
            "topic": topic,
            "rooms": ROOMS,
            "users": User.objects.exclude(pk=request.user.pk),
        },
    )


@login_required
def room(request, room="lobby"):
    if room not in ROOMS:
        raise Http404
    return render_chat(request, f"#{room}", f"chat:{room}")


@login_required
def private(request, username):
    other = get_object_or_404(User, username=username)
    first, second = sorted([request.user.pk, other.pk])
    return render_chat(request, f"@{other.username}", f"private:{first}:{second}")
