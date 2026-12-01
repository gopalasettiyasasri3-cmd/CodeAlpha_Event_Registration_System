from django.urls import path
from .api_views import (
    EventListAPI, EventDetailAPI, RegisterForEventAPI,
    MyRegistrationsAPI, CancelRegistrationAPI,
)

urlpatterns = [
    path("events/", EventListAPI.as_view(), name="api-events"),
    path("events/<int:pk>/", EventDetailAPI.as_view(), name="api-event-detail"),
    path("events/<int:event_id>/register/", RegisterForEventAPI.as_view(), name="api-register"),
    path("my-registrations/", MyRegistrationsAPI.as_view(), name="api-my-registrations"),
    path("registrations/<int:registration_id>/cancel/", CancelRegistrationAPI.as_view(), name="api-cancel"),
]
