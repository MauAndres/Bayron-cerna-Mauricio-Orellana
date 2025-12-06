from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UserRegistrationForm(UserCreationForm):
    USER_TYPES = [
        ('vendedor', 'Vendedor'),
        ('gerente', 'Gerente'),
    ]
    
    user_type = forms.ChoiceField(
        choices=USER_TYPES, 
        label="Tipo de Usuario",
        help_text="Seleccione el rol que tendrá el usuario."
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']
