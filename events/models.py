from django.db import models

# Create your models here.
"""FitConnect - events app models (Sprint 1, FC-03)."""
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class Event(models.Model):
    """A fitness meetup created by an organiser (e.g. run, yoga, hike)."""

    class EventType(models.TextChoices):
        RUNNING = "running", "Running club"
        YOGA = "yoga", "Yoga class"
        HIKE = "hike", "Group hike"
        FOOTBAAL = "footbal", "Footbal game"
        FITNESS = "fitness", "Fitness"
        OTHER = "other", "Other"

    organiser = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="events_created",
    )
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    event_type = models.CharField(
        max_length=20, choices=EventType.choices, default=EventType.OTHER
    )
    location = models.CharField(max_length=200)
    starts_at = models.DateTimeField()
    capacity = models.PositiveIntegerField(
        default=10, validators=[MinValueValidator(1)]
    )
    image_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["starts_at"]  # soonest first, handy for the dashboard

    def __str__(self):
        return f"{self.title} ({self.starts_at:%d %b %Y %H:%M})"

    def clean(self):
        """Reject events in the past."""
        if self.starts_at and self.starts_at <= timezone.now():
            raise ValidationError({"starts_at": "Event date must be in the future."})

    @property
    def attendee_count(self):
        return self.rsvps.count()

    @property
    def spots_left(self):
        return max(self.capacity - self.attendee_count, 0)

    def is_full(self):
        return self.attendee_count >= self.capacity

    def is_upcoming(self):
        return self.starts_at > timezone.now()


class Rsvp(models.Model):
    """A user's reservation on an event. One RSVP per user per event."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="rsvps"
    )
    event = models.ForeignKey(
        Event, on_delete=models.CASCADE, related_name="rsvps"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "event"], name="unique_rsvp")
        ]

    def __str__(self):
        return f"{self.user} -> {self.event.title}"