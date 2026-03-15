from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User

class SignUpForm(UserCreationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control",
        "placeholder": "Username"
    }))
    first_name = forms.CharField(widget=forms.TextInput(attrs={
        "placeholder": "Enter your first name"
    }))
    last_name = forms.CharField(widget=forms.TextInput(attrs={
        "placeholder": "Enter your last name"
    }))
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        "placeholder": "Enter your email"
    }))
    phone = forms.CharField(widget=forms.TextInput(attrs={
        "placeholder": "+998 xx xxx xx xx"
    }))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": "Password"
    }))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": "Confirm password"
    }))
    country = forms.ChoiceField(choices=User.country_choices, widget=forms.Select(attrs={
        "class": "form-control"
    }))

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "phone", "country"]
        

class SignInForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        "class":"form-control",
        "placeholder":"Username"
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        "class":"form-control",
        "placeholder":"password"
    }))