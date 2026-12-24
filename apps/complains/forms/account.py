from django import forms
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password

from .base import StyledFormMixin
from apps.core.models import User


class SignupForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "password")
        widgets = {
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "password": forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["last_name"].required = True
        self.fields["first_name"].required = True

    def clean_email(self):
        email = User.objects.normalize_email(self.cleaned_data["email"])

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Email already exists!")

        return email

    def clean_password(self):
        password = self.cleaned_data["password"]
        validate_password(password)
        return password

    def create_user(self, role):
        return User.objects.create_user(**self.cleaned_data, **{role.flag: True})


class LoginForm(StyledFormMixin, forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={"autocomplete": "email"}))
    password = forms.CharField(
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "current-password"}),
    )

    def clean_email(self):
        return User.objects.normalize_email(self.cleaned_data["email"])

    def get_user(self, request, role):
        user = authenticate(request, **self.cleaned_data)

        if user and not user.deleted_at and role.matches(user):
            return user

        return None
