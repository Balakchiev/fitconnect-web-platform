from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from events.models import Event, Rsvp

User = get_user_model()


class Command(BaseCommand):
    help = "Load demo data for the FitConnect live demo"

    def handle(self, *args, **options):
        # Create demo users
        alice, _ = User.objects.get_or_create(username="alice", defaults={"password": "demo1234"})
        bob, _ = User.objects.get_or_create(username="bob", defaults={"password": "demo1234"})
        charlie, _ = User.objects.get_or_create(username="charlie", defaults={"password": "demo1234"})

        # Create demo events
        e1, _ = Event.objects.get_or_create(
            title="Morning Yoga in the Park",
            defaults={
                "organiser": alice,
                "description": "Relaxing yoga session for all levels. Bring your own mat!",
                "event_type": "yoga",
                "location": "Hyde Park, London",
                "starts_at": timezone.now() + timedelta(days=3),
                "capacity": 15,
            },
        )
        e2, _ = Event.objects.get_or_create(
            title="5K Riverside Run",
            defaults={
                "organiser": bob,
                "description": "Casual 5K run along the Thames. All paces welcome.",
                "event_type": "running",
                "location": "Thames Path, Greenwich",
                "starts_at": timezone.now() + timedelta(days=5),
                "capacity": 25,
            },
        )
        e3, _ = Event.objects.get_or_create(
            title="Weekend Hill Hike",
            defaults={
                "organiser": alice,
                "description": "Moderate 10km hike with great views. Pack lunch and water.",
                "event_type": "hike",
                "location": "Box Hill, Surrey",
                "starts_at": timezone.now() + timedelta(days=7),
                "capacity": 10,
            },
        )
        e4, _ = Event.objects.get_or_create(
            title="HIIT Bootcamp",
            defaults={
                "organiser": charlie,
                "description": "High intensity interval training. 45 minutes, no equipment needed.",
                "event_type": "other",
                "location": "Regent's Park, London",
                "starts_at": timezone.now() + timedelta(days=2),
                "capacity": 20,
            },
        )

        # Add some RSVPs
        Rsvp.objects.get_or_create(user=bob, event=e1)
        Rsvp.objects.get_or_create(user=charlie, event=e1)
        Rsvp.objects.get_or_create(user=alice, event=e2)
        Rsvp.objects.get_or_create(user=charlie, event=e2)
        Rsvp.objects.get_or_create(user=bob, event=e3)

        self.stdout.write(self.style.SUCCESS("Demo data loaded: 3 users, 4 events, 5 RSVPs"))