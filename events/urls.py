from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("events/", views.event_list, name="events"),
    path("events/mine/", views.my_events, name="my_events"),
    path("events/new/", views.event_create, name="event_create"),
    path("events/<int:pk>/", views.event_detail, name="event_detail"),
    path("events/<int:pk>/edit/", views.event_edit, name="event_edit"),
    path("events/<int:pk>/delete/", views.event_delete, name="event_delete"),
    path("events/<int:pk>/join/", views.join_event, name="join_event"),
    path("events/<int:pk>/cancel/", views.cancel_rsvp, name="cancel_rsvp"),
]
