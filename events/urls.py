from django.urls import path

from . import views


urlpatterns = [
    path("events/", views.event_list, name="event_list"),
    path("create/", views.event_create, name="event_create"),
    path("<int:event_id>/join/", views.join_event, name="join_event"),
]