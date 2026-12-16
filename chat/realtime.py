from django.core.exceptions import PermissionDenied
from django_asgi_realtime.topics import Topic, register

ROOMS = ["lobby", "python", "django"]


@register
class ChatRoom(Topic):
    pattern = "chat:<slug:room>"
    presence = True

    async def authorize(self, user, topic, params):
        return user.is_authenticated and params["room"] in ROOMS

    async def receive(self, user, topic, params, data):
        text = str(data.get("text", "")).strip()[:500]
        if not text:
            raise PermissionDenied
        await self.broadcast(topic, {"name": user.get_username(), "text": text})


@register
class PrivateRoom(ChatRoom):
    pattern = "private:<int:first>:<int:second>"

    async def authorize(self, user, topic, params):
        return user.is_authenticated and user.pk in (params["first"], params["second"])
