from django.urls import path

from . import views


urlpatterns = [
    path("events/", views.event_list, name="event_list"),
    path("events/<int:event_id>/cancel/",views.cancel_rsvp, name="cancel_rsvp",),
    path("create/", views.event_create, name="event_create"),
    path("<int:event_id>/join/", views.join_event, name="join_event"),
]