from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Event, Registration
from .serializers import EventSerializer, RegistrationSerializer

class EventListAPI(generics.ListAPIView):
    queryset = Event.objects.order_by("event_date")
    serializer_class = EventSerializer
    permission_classes = [permissions.AllowAny]

class EventDetailAPI(generics.RetrieveAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.AllowAny]

class RegisterForEventAPI(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, event_id):
        event = get_object_or_404(Event, pk=event_id)
        with transaction.atomic():
            event = Event.objects.select_for_update().get(pk=event.pk)
            registration = Registration.objects.filter(user=request.user, event=event).first()
            if registration and registration.status == Registration.Status.ACTIVE:
                return Response({"detail": "You are already registered for this event."},
                                status=status.HTTP_400_BAD_REQUEST)
            if event.active_registration_count >= event.capacity:
                return Response({"detail": "This event is full."},
                                status=status.HTTP_400_BAD_REQUEST)
            if registration:
                registration.status = Registration.Status.ACTIVE
                registration.save(update_fields=["status"])
            else:
                registration = Registration.objects.create(
                    user=request.user, event=event, status=Registration.Status.ACTIVE
                )
        return Response(RegistrationSerializer(registration).data,
                       status=status.HTTP_201_CREATED)

class MyRegistrationsAPI(generics.ListAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user).select_related("event")

class CancelRegistrationAPI(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, registration_id):
        registration = get_object_or_404(
            Registration, pk=registration_id, user=request.user
        )
        if registration.status == Registration.Status.CANCELLED:
            return Response({"detail": "Registration is already cancelled."},
                           status=status.HTTP_400_BAD_REQUEST)
        registration.status = Registration.Status.CANCELLED
        registration.save(update_fields=["status"])
        return Response({"detail": "Registration cancelled successfully."})
