from django.contrib import admin
from .models import Category, Step, Ingredient, Recipe

admin.site.register(Category)
admin.site.register(Step)
admin.site.register(Ingredient)
admin.site.register(Recipe)