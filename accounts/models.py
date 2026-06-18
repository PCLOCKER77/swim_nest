from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
import uuid


class CustomUserManager(BaseUserManager):

    def create_user(self, phone_number, password=None, **extra_fields):

        if not phone_number:
            raise ValueError("Phone number is required")

        user = self.model(
            phone_number=phone_number,
            **extra_fields
        )

        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_superuser(self, phone_number, password=None, **extra_fields):

        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'super_admin')

        return self.create_user(
            phone_number=phone_number,
            password=password,
            **extra_fields
        )

class User(AbstractUser):

    ROLE_CHOICES = (
        ('super_admin', 'Super Admin'),
        ('admin', 'Admin'),
        ('receptionist', 'Receptionist'),
        ('trainer', 'Trainer'),
        ('owner', 'Owner'),
        ('customer', 'Customer'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    phone_number = models.CharField(max_length=15, unique=True, db_index=True)

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, db_index=True)

    is_phone_verified = models.BooleanField(default=False)

    username = None

    USERNAME_FIELD = 'phone_number'

    REQUIRED_FIELDS = []

    objects = CustomUserManager()




class OTP(models.Model):

    phone_number = models.CharField(max_length=15)

    otp = models.CharField(max_length=6)

    created_at = models.DateTimeField(auto_now_add=True)

    is_verified = models.BooleanField(default=False)