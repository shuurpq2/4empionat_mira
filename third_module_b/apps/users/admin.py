from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
  list_display = ["email"]
  ordering = []
  
  fieldsets = ((None, {"fields": ("email", "password", "is_active", "is_staff", "is_superuser", "last_login", "joined_at", "groups", "user_permissions")}),)
  readonly_fields = ("last_login", "joined_at")

  add_fieldsets = ((None, {"fields": ("email", "password1", "password2")}),)