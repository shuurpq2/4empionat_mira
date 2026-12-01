from django.contrib import admin
from .models import Category, Step, Ingredient, Recipe, RecipeImage

admin.site.register(Category)
admin.site.register(Step)
admin.site.register(Ingredient)
admin.site.register(RecipeImage)

class RecipeImageInline(admin.TabularInline):
  model = RecipeImage
  extra = 1
  fields = ["image"]

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
  list_display = ["name"]
  inlines = [RecipeImageInline]