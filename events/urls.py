from django.urls import path
from . import views

urlpatterns = [
    path("events/new/", views.event_create, name="event_create"),
    path("events/<int:pk>/", views.event_detail, name="event_detail"),
]