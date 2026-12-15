from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from apps.accounts.models import User
from apps.accounts.forms import (
    CustomUserCreationForm, CustomUserChangeForm
)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User 
    list_display = (
        'id', 'email', 'first_name', 'last_name', 'is_active', 
        'is_staff', 'is_email_verified'
    )
    list_display_links = ('id', 'email')
    list_filter = (
        'is_active', 'is_staff', 'is_superuser',
        'is_email_verified', 'is_phone_verified'
    )
    search_fields = ('email', 'phone', 'first_name', 'last_name')
    ordering = ('-id',)
    list_per_page = 25
    readonly_fields = (
        'last_login', 'updated_at', 
        'is_email_verified', 'is_phone_verified'
    )
    fieldsets = (
        ('Авторизация',{"fields":('email', 'phone', 'password')}),
        ('Личная информация',{"fields":('first_name', 'last_name', 'avatar')}),
        ('Подтверждение данных',{
                "fields":('is_email_verified', 'is_phone_verified')
            }
        ),
        ('Права доступа',{
            "fields":('is_active', 'is_staff', 'is_superuser', 
                      'groups', 'user_permissions')
            }
        ),
        ('Даты',{"fields":('last_login', 'date_joined', 'updated_at')}),
    )
    add_fieldsets = (
        ('Создание пользователя',{
            "classes":('wide',),
            "fields":(
                'email', 'phone', 'first_name', 'last_name',
                'usable_password', 'password1', 'password2'
                )
            }
        ),
    )
    filter_horizontal = ('groups', 'user_permissions')