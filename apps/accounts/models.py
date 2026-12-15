from django.db import models
from django.db.models import Q
from django.db.models.functions import Lower
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

from apps.accounts.managers import UserManager


class User(AbstractUser):
    username = None 

    email = models.EmailField(unique=True, null=True, blank=True)
    phone_validator = RegexValidator(
        regex=r"^\+[1-9]\d{7,14}$",
        message='Введите номер в формате +996700700700'
    )
    phone = models.CharField(
        max_length=16, validators=[phone_validator],
        unique=True, blank=True, null=True, verbose_name="Номер телефона"
    )
    avatar = models.ImageField(
        upload_to='avatars', blank=True, verbose_name="Фото профиля"
    )
    is_email_verified = models.BooleanField(
        verbose_name="email подтверждён", 
        default=False
    )
    is_phone_verified = models.BooleanField(
        verbose_name="телефон подтверждён",
        default=False
    )
    updated_at = models.DateTimeField(verbose_name="Дата обновления", auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    class Meta:
        verbose_name="пользователь"
        verbose_name_plural="Пользователи"
        ordering = ['-date_joined']
        constraints = [
            models.UniqueConstraint(
                Lower('email'), name='unique_user_email_ci'
            ),
            models.CheckConstraint(
                condition=(
                    (Q(email__isnull=False) & ~Q(email=''))
                    |
                    (Q(phone__isnull=False) & ~Q(phone=''))
                ),
                name='user_email_or_phone_required'
            ),
        ]

    def normalize_contacts(self):
        self.email = (
            self.email.strip().lower() or None 
            if self.email else None 
        )
        self.phone = (
            self.phone.strip().lower() or None 
            if self.phone else None 
        )

    def clean(self):
        super().clean()
        self.normalize_contacts()

    def save(self, *args, **kwargs):
        self.normalize_contacts()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email or self.phone or str(self.pk)