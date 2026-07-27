from django.test import TestCase

# Create your tests here.
"""Sprint 1 unit tests for the Event model (FC-03) - TDD evidence."""
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.test import TestCase
from django.utils import timezone

from events.models import Event, Rsvp

User = get_user_model()


def future(days=7):
    return timezone.now() + timedelta(days=days)


class EventModelTests(TestCase):
    def setUp(self):
        self.organiser = User.objects.create_user("alex", password="testpass123")
        self.event = Event.objects.create(
            organiser=self.organiser,
            title="Sunrise Yoga",
            location="City Park",
            starts_at=future(),
            capacity=2,
        )

    def test_event_in_the_past_is_rejected(self):
        past_event = Event(
            organiser=self.organiser,
            title="Old Run",
            location="Riverside",
            starts_at=timezone.now() - timedelta(days=1),
        )
        with self.assertRaises(ValidationError):
            past_event.full_clean()

    def test_spots_left_decreases_with_rsvps(self):
        self.assertEqual(self.event.spots_left, 2)
        user = User.objects.create_user("mira", password="testpass123")
        Rsvp.objects.create(user=user, event=self.event)
        self.assertEqual(self.event.spots_left, 1)

    def test_is_full_when_capacity_reached(self):
        for name in ("u1", "u2"):
            u = User.objects.create_user(name, password="testpass123")
            Rsvp.objects.create(user=u, event=self.event)
        self.assertTrue(self.event.is_full())

    def test_duplicate_rsvp_is_blocked(self):
        user = User.objects.create_user("mira", password="testpass123")
        Rsvp.objects.create(user=user, event=self.event)
        with self.assertRaises(IntegrityError):
            Rsvp.objects.create(user=user, event=self.event)

    def test_events_ordered_soonest_first(self):
        Event.objects.create(
            organiser=self.organiser,
            title="Later Hike",
            location="Hills",
            starts_at=future(days=14),
        )
        titles = list(Event.objects.values_list("title", flat=True))
        self.assertEqual(titles, ["Sunrise Yoga", "Later Hike"])

    def test_detail_page_shows_event(self):
        response = self.client.get(f"/events/{self.event.pk}/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Sunrise Yoga")

    def test_detail_page_404_for_missing_event(self):
        response = self.client.get("/events/9999/")
        self.assertEqual(response.status_code, 404)

    def test_organiser_can_edit_event(self):
        self.client.force_login(self.organiser)
        response = self.client.get(f"/events/{self.event.pk}/edit/")
        self.assertEqual(response.status_code, 200)

    def test_other_user_cannot_edit_event(self):
        other = User.objects.create_user("other", password="testpass123")
        self.client.force_login(other)
        response = self.client.get(f"/events/{self.event.pk}/edit/")
        self.assertEqual(response.status_code, 403)

    def test_edit_updates_event_title(self):
        self.client.force_login(self.organiser)
        self.client.post(f"/events/{self.event.pk}/edit/", {
            "title": "Evening Yoga",
            "event_type": "yoga",
            "location": "City Park",
            "starts_at": self.event.starts_at.strftime("%Y-%m-%dT%H:%M"),
            "capacity": 2,
        })
        self.event.refresh_from_db()
        self.assertEqual(self.event.title, "Evening Yoga")

    def test_organiser_can_delete_event(self):
        self.client.force_login(self.organiser)
        response = self.client.post(f"/events/{self.event.pk}/delete/")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Event.objects.count(), 0)

    def test_other_user_cannot_delete_event(self):
        other = User.objects.create_user("other", password="testpass123")
        self.client.force_login(other)
        response = self.client.post(f"/events/{self.event.pk}/delete/")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(Event.objects.count(), 1)

    def test_create_event_requires_login(self):
        response = self.client.get("/events/new/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)

    def test_create_event_saves_to_database(self):
        self.client.force_login(self.organiser)
        self.client.post("/events/new/", {
            "title": "Park Run",
            "event_type": "running",
            "location": "Hyde Park",
            "starts_at": (timezone.now() + timedelta(days=3)).strftime("%Y-%m-%dT%H:%M"),
            "capacity": 15,
        })
        self.assertTrue(Event.objects.filter(title="Park Run").exists())

    def test_create_event_sets_organiser_automatically(self):
        self.client.force_login(self.organiser)
        self.client.post("/events/new/", {
            "title": "Beach Yoga",
            "event_type": "yoga",
            "location": "Brighton Beach",
            "starts_at": (timezone.now() + timedelta(days=5)).strftime("%Y-%m-%dT%H:%M"),
            "capacity": 20,
        })
        event = Event.objects.get(title="Beach Yoga")
        self.assertEqual(event.organiser, self.organiser)

    def test_edit_event_requires_login(self):
        response = self.client.get(f"/events/{self.event.pk}/edit/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)

    def test_delete_event_requires_login(self):
        response = self.client.post(f"/events/{self.event.pk}/delete/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)

    def test_delete_confirmation_page_loads(self):
        self.client.force_login(self.organiser)
        response = self.client.get(f"/events/{self.event.pk}/delete/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Sunrise Yoga")