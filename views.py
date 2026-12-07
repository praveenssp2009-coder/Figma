from django.shortcuts import render, redirect
from .forms import RegistrationForm
from .models import Registration

def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "registrations/success.html", {"name": form.cleaned_data["full_name"]})
    else:
        form = RegistrationForm()
    return render(request, "registrations/register.html", {"form": form})

def registration_list(request):
    registrations = Registration.objects.order_by("-registered_at")
    return render(request, "registrations/registration_list.html", {"registrations": registrations})
