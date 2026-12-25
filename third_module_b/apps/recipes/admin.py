from django.contrib import admin
from .models import Category, Ingredient, RecipeIngredient, Recipe

admin.site.register(Category)
admin.site.register(Ingredient)
admin.site.register(RecipeIngredient)
admin.site.register(Recipe)