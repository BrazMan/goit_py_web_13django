from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.forms import ModelForm, CharField, EmailField, PasswordInput, TextInput, EmailInput


class UserRegisterForm(UserCreationForm):
    username = CharField(max_length=20, min_length=3, required=True,
                         widget=TextInput(attrs={'class': 'form-control', 'placeholder': 'Megalodon2002'}))
    email = EmailField(required=True,
                       widget=EmailInput(attrs={'class': 'form-control', 'placeholder': 'mega02@gmail.com'}))
    password1 = CharField(required=True,
                          widget=PasswordInput(attrs={'class': 'form-control', 'placeholder': 'mega-password'}))
    password2 = CharField(required=True,
                          widget=PasswordInput(attrs={'class': 'form-control', 'placeholder': 'mega-password'}))

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class UserLoginForm(AuthenticationForm):
    username = CharField(max_length=20, min_length=3, required=True, widget=TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}))
    password = CharField(required=True, widget=PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))

    class Meta:
        model = User
        fields = ('username', 'password')