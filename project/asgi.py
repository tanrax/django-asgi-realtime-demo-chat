import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project.settings")

from django_asgi_realtime.asgi import get_asgi_application  # noqa: E402

application = get_asgi_application()
