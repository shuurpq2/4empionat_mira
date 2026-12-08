from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.core.exceptions import ValidationError

class UserManager(BaseUserManager):
  def create_user(self, email: str, password: str = None, **extra_kwargs):
    if not email:
      raise ValidationError("User must have email")

    email = self.normalize_email(email)

    user = self.model(email=email, **extra_kwargs)
    user.set_password(password)
    user.save(using=self._db)

    return user

  def create_superuser(self, email: str, password: str = None, **extra_kwargs):
    extra_kwargs.setdefault("is_staff", True)
    extra_kwargs.setdefault("is_superuser", True)

    return self.create_user(email, password, **extra_kwargs)

class User(AbstractBaseUser, PermissionsMixin):
  email = models.CharField("Email", max_length=32, unique=True)
  is_active = models.BooleanField("Is active", default=True)
  is_staff = models.BooleanField("Is staff", default=False)
  is_superuser = models.BooleanField("Is superuser", default=False)
  joined_at = models.DateTimeField("Joined at", auto_now_add=True)

  objects = UserManager()

  USERNAME_FIELD = "email"
  REQUIRED_FIELDS = []