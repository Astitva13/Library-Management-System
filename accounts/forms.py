from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class AdminUserCreateForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=(
            ('User', 'User'),
            ('Librarian', 'Librarian'),
        )
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'role']