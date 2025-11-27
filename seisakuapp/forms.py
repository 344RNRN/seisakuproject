from django import forms
from .models import Strategy
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "password1", "password2")

class StrategyForm(forms.ModelForm):
    class Meta:
        model = Strategy
        fields = ['game', 'title', 'content', 'image']