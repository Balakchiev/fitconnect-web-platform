from django import forms

from .models import Event


class EventForm(forms.ModelForm):
    starts_at = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"})
    )
    image_url = forms.URLField(
        required=False,
        label="Event image URL",
        widget=forms.URLInput(attrs={"placeholder": "https://example.com/photo.jpg"}),
    )

    class Meta:
        model = Event
        fields = ["title", "description", "event_type", "location", "starts_at", "capacity", "image_url"]