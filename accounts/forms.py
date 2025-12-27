from django import forms
from django.contrib.auth.models import User

class UserRegestrationForms(forms.Form):
    username = forms.CharField(max_length=150, label="Username")
    email = forms.EmailField(label="Email")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")


class UserLoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField()