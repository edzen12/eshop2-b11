from django.contrib.auth.forms import (
    AdminUserCreationForm, UserChangeForm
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