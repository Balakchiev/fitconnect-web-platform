from django.urls import path

from . import views


urlpatterns = [
    path("events/", views.event_list, name="event_list"),
    path("events/new/", views.event_create, name="event_create"),
    path("events/<int:pk>/", views.event_detail, name="event_detail"),
    path("events/<int:pk>/edit/", views.event_edit, name="event_edit"),
    path("events/<int:pk>/delete/", views.event_delete, name="event_delete"),
    path("events/<int:event_id>/join/", views.join_event, name="join_event"),
    path(
        "events/<int:event_id>/cancel/",
        views.cancel_rsvp,
        name="cancel_rsvp",
    ),
]