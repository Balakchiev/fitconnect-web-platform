from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EventForm
from .models import Event, Rsvp


def _redirect_next(request, default_name):
    """Redirect back to a posted 'next' path if it's a safe local path, else fall back."""
    next_url = request.POST.get("next")
    if next_url and next_url.startswith("/"):
        return redirect(next_url)
    return redirect(default_name)


@login_required
def event_list(request):
    events = Event.objects.all()
    joined_events = list(
        Rsvp.objects.filter(user=request.user).values_list("event_id", flat=True)
    )
    return render(
        request,
        "events/event_list.html",
        {
            "events": events,
            "joined_events": joined_events,
            "showing_mine": False,
        },
    )


@login_required
def my_events(request):
    events = Event.objects.filter(organiser=request.user)
    joined_events = list(
        Rsvp.objects.filter(user=request.user).values_list("event_id", flat=True)
    )
    return render(
        request,
        "events/event_list.html",
        {
            "events": events,
            "joined_events": joined_events,
            "showing_mine": True,
        },
    )


@login_required
def dashboard(request):
    joined_events = Event.objects.filter(rsvps__user=request.user).order_by("starts_at")
    return render(request, "events/dashboard.html", {"joined_events": joined_events})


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
    return render(request, "events/event_form.html", {"form": form})


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, "events/event_detail.html", {"event": event})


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
    return render(request, "events/event_form.html", {"form": form, "editing": True})


@login_required
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if event.organiser != request.user:
        return HttpResponseForbidden("You can only delete your own events.")
    if request.method == "POST":
        event.delete()
        return redirect("home")
    return render(request, "events/event_confirm_delete.html", {"event": event})


@login_required
def join_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == "POST":
        Rsvp.objects.get_or_create(user=request.user, event=event)
    return _redirect_next(request, "events")


@login_required
def cancel_rsvp(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == "POST":
        Rsvp.objects.filter(user=request.user, event=event).delete()
    return _redirect_next(request, "events")
