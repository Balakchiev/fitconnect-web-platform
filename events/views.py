from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import EventForm
from .models import Event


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