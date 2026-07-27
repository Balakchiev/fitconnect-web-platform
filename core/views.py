from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from events.models import Event


def home(request):
    return render(request, "home.html")


@login_required
def dashboard(request):
    joined_events = Event.objects.filter(
        rsvps__user=request.user
    ).distinct()

    return render(
        request,
        "dashboard.html",
        {
            "joined_events": joined_events,
        },
    )