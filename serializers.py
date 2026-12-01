from rest_framework import serializers
from .models import Event, Registration

class EventSerializer(serializers.ModelSerializer):
    registered_count = serializers.IntegerField(source="active_registration_count", read_only=True)
    remaining_seats = serializers.IntegerField(source="seats_remaining", read_only=True)

    class Meta:
        model = Event
        fields = [
            "id", "title", "description", "location", "event_date",
            "capacity", "registered_count", "remaining_seats", "organizer"
        ]
        read_only_fields = ["organizer"]

class RegistrationSerializer(serializers.ModelSerializer):
    event_title = serializers.CharField(source="event.title", read_only=True)
    event_date = serializers.DateTimeField(source="event.event_date", read_only=True)
    event_location = serializers.CharField(source="event.location", read_only=True)

    class Meta:
        model = Registration
        fields = ["id", "event", "event_title", "event_date", "event_location", "status", "registered_at"]
