from django.urls import include, path
from django_asgi_realtime.multiplex import endpoint

from chat import views

urlpatterns = [
    path("", views.room, name="index"),
    path("room/<slug:room>/", views.room, name="room"),
    path("private/<str:username>/", views.private, name="private"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("realtime/", endpoint),
]
