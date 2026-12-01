from django.contrib import admin
from .models import Event, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "event_date", "location", "capacity", "organizer")
    list_filter = ("event_date",)
    search_fields = ("title", "location", "organizer__username")
    ordering = ("event_date",)

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("user", "event", "status", "registered_at")
    list_filter = ("status", "event")
    search_fields = ("user__username", "event__title")
