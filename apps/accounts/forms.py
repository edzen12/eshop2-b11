from django import forms
from django.contrib.auth.forms import (
    AdminUserCreationForm, UserChangeForm, BaseUserCreationForm
)
from apps.accounts.models import User


class CustomUserCreationForm(AdminUserCreationForm):
    class Meta(AdminUserCreationForm.Meta):
        model = User 
        fields = (
            'email',
            'phone',
            'first_name',
            'last_name',
        )

class CustomUserChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model=User 
        fields = '__all__'


class RegisterForm(BaseUserCreationForm):
    email=forms.EmailField(label='Электронная почта', required=True)

    class Meta:
        model = User 
        fields = (
            'first_name', 'last_name', 'email', 'phone',
            'password1', 'password2'
        )

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Пользователь с таким email существует')
        return email