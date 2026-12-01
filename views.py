from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from .forms import SignUpForm
from .models import Event, Registration

def home(request):
    events = Event.objects.order_by("event_date")
    return render(request, "events/home.html", {"events": events})

def signup(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account was created.")
            return redirect("home")
    else:
        form = SignUpForm()
    return render(request, "events/signup.html", {"form": form})

@login_required
def register_event(request, event_id):
    if request.method != "POST":
        return redirect("home")
    event = get_object_or_404(Event, pk=event_id)
    with transaction.atomic():
        event = Event.objects.select_for_update().get(pk=event.pk)
        registration = Registration.objects.filter(user=request.user, event=event).first()
        if registration and registration.status == Registration.Status.ACTIVE:
            messages.info(request, "You are already registered for this event.")
        elif event.active_registration_count >= event.capacity:
            messages.error(request, "Sorry, this event is full.")
        elif registration:
            registration.status = Registration.Status.ACTIVE
            registration.save(update_fields=["status"])
            messages.success(request, f"Registered for {event.title}!")
        else:
            Registration.objects.create(user=request.user, event=event)
            messages.success(request, f"Registered for {event.title}!")
    return redirect("my-registrations")

@login_required
def my_registrations(request):
    registrations = Registration.objects.filter(user=request.user).select_related("event")
    return render(request, "events/my_registrations.html", {"registrations": registrations})

@login_required
def cancel_registration(request, registration_id):
    if request.method == "POST":
        registration = get_object_or_404(Registration, pk=registration_id, user=request.user)
        if registration.status == Registration.Status.ACTIVE:
            registration.status = Registration.Status.CANCELLED
            registration.save(update_fields=["status"])
            messages.success(request, "Registration cancelled.")
    return redirect("my-registrations")
