from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.contrib import messages
from vehicles.models import Vehicle
from .forms import UserRegistrationForm

# La vista de registro ha sido movida al Admin de Django (CustomUserAdmin)

