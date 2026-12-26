from django.contrib import admin
from .models import Category, Ingredient, RecipeIngredient, RecipeImage, Recipe

admin.site.register(Category)
admin.site.register(Ingredient)
admin.site.register(RecipeIngredient)
admin.site.register(RecipeImage)

class RecipeIngredientInline(admin.TabularInline):
  model = RecipeIngredient
  extra = 0

class RecipeImageInline(admin.TabularInline):
  model = RecipeImage
  extra = 0
  readonly_fields = ("thumbnail",)

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
  inlines = [RecipeIngredientInline, RecipeImageInline]