from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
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

            return redirect("event_detail", pk=event.pk)
    else:
        form = EventForm()

    return render(
        request,
        "events/event_form.html",
        {"form": form},
    )


def event_list(request):
    events = Event.objects.all()

    joined_events = []

    if request.user.is_authenticated:
        joined_events = list(
            Rsvp.objects.filter(
                user=request.user
            ).values_list("event_id", flat=True)
        )

    return render(
        request,
        "events/event_list.html",
        {
            "events": events,
            "joined_events": joined_events,
        },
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


@login_required
def cancel_rsvp(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == "POST":
        Rsvp.objects.filter(
            user=request.user,
            event=event,
        ).delete()

    return redirect("event_list")


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)

    return render(
        request,
        "events/event_detail.html",
        {"event": event},
    )


@login_required
def event_edit(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if event.organiser != request.user:
        return HttpResponseForbidden("You can only edit your own events.")

    if request.method == "POST":
        form = EventForm(request.POST, instance=event)

        if form.is_valid():
            form.save()
            return redirect("event_detail", pk=event.pk)
    else:
        form = EventForm(instance=event)

    return render(
        request,
        "events/event_form.html",
        {
            "form": form,
            "editing": True,
        },
    )


@login_required
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if event.organiser != request.user:
        return HttpResponseForbidden("You can only delete your own events.")

    if request.method == "POST":
        event.delete()
        return redirect("home")

    return render(
        request,
        "events/event_confirm_delete.html",
        {"event": event},
    )