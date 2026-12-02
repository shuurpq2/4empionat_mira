from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
  list_display = ("email", "is_active", "is_staff")
  list_filter = ("email", "is_active", "is_staff")
  search_fields = ("email",)
  ordering = ("email",)

  fieldsets = (("Основные данные", {"fields": ("email", "password")}),
               ("Права доступа", {"fields": ("is_active", "is_staff", "groups")}),
               ("Важные даты", {"fields": ("last_login", "date_joined")}),)
  readonly_fields = ("last_login", "date_joined")

  add_fieldsets = ((None, {"fields": ("email", "password1", "password2", "is_staff", "is_active")}),)