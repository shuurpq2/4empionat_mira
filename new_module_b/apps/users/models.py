from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from apps.recipes.models import Recipe

class UserManager(BaseUserManager):
  def create_user(self, email: str, password: str | None = None, **extra_fields):
    if not email:
      raise ValueError("У пользователя должен быть email")

    email = self.normalize_email(email)

    user = self.model(email=email, **extra_fields)
    user.set_password(password)
    user.save(using=self._db)

    return user

  def create_superuser(self, email: str, password: str | None = None, **extra_fields):
    extra_fields.setdefault("is_staff", True)
    extra_fields.setdefault("is_superuser", True)

    return self.create_user(email, password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
  email = models.EmailField("Email", unique=True)
  is_staff = models.BooleanField("Является персоналом", default=False)
  is_active = models.BooleanField("Активен", default=True)
  date_joined = models.DateTimeField("Дата регистрации", auto_now_add=True)
  favorite_recipes = models.ManyToManyField(Recipe, verbose_name="Избранные рецепты", related_name="favorited_users")

  objects = UserManager()

  USERNAME_FIELD = "email"