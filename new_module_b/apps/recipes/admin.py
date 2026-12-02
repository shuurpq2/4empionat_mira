from django.contrib import admin
from .models import Category, Step, Ingredient, Recipe, RecipeImage
from django.forms.models import BaseInlineFormSet
from django.core.exceptions import ValidationError

admin.site.register(Category)
admin.site.register(Step)
admin.site.register(Ingredient)
admin.site.register(RecipeImage)

class RecipeImageInlineFormset(BaseInlineFormSet):
  def clean(self):
    super().clean()

    active_images_count = 0
    for form in self.forms:
      if form.cleaned_data and not form.cleaned_data.get("DELETE", False):
        active_images_count += 1

    if active_images_count < 2:
      raise ValidationError("В рецепте должно быть минимум 2 изображения")

class RecipeImageInline(admin.TabularInline):
  model = RecipeImage
  extra = 1
  fields = ["image"]
  formset = RecipeImageInlineFormset

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
  list_display = ["title"]
  inlines = [RecipeImageInline]