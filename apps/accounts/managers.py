from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager):
    def create_user(self, email=None, password=None, **extra_fields):
        email = email.strip().lower() if email else None 
        phone = extra_fields.get('phone')
        phone = phone.strip() if phone else None

        if not email and not phone:
            raise ValueError("Укажите email или номер телефона")

        extra_fields['phone'] = phone 
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)

        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user 

    def create_superuser(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Укажите email администратора')
        if not password:
            raise ValueError('Укажите пароль администратора')
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        if extra_fields.get('is_staff') is not True:
            raise ValueError("Суперюзер должен иметь is_staff=True")
        if extra_fields.get('is_superuser') is not True:
            raise ValueError("Суперюзер должен иметь is_superuser=True")
        return self.create_user(
            email=email, password=password, **extra_fields
        )

    def get_by_natural_key(self, username):
        if not username:
            raise self.model.DoesNotExist
        return self.get(email__exact=username.strip())