from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
  fieldsets = ((None, {"fields": ("user", "recipe", "price", "payment_status")}),)