from django.contrib import admin
from .models import Event, Rsvp


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "event_type",
        "location",
        "starts_at",
        "capacity",
        "organiser",
    )

    list_filter = (
        "event_type",
        "starts_at",
    )

    search_fields = (
        "title",
        "location",
        "description",
    )

    ordering = ("starts_at",)


@admin.register(Rsvp)
class RsvpAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "event",
        "created_at",
    )

    search_fields = (
        "user__username",
        "event__title",
    )