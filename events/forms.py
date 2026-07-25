from django import forms

from .models import Event


class EventForm(forms.ModelForm):
    starts_at = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"})
    )

    class Meta:
        model = Event
        fields = ["title", "description", "event_type", "location", "starts_at", "capacity"]