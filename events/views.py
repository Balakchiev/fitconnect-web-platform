from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EventForm
from .models import Event, Rsvp


@login_required
def event_create(request):
    if request.method == "POST":
        form = EventForm(request.POST)

        if form.is_valid():
            event = form.save(commit=False)
            event.organiser = request.user
            event.save()

            return redirect("event_create")
    else:
        form = EventForm()

    return render(
        request,
        "events/event_form.html",
        {"form": form},
    )
def event_list(request):
    events = Event.objects.all()

    return render(
        request,
        "events/event_list.html",
        {"events": events},
    )

@login_required
def join_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == "POST" and not event.is_full():
        Rsvp.objects.get_or_create(
            user=request.user,
            event=event,
        )

    return redirect("event_list")