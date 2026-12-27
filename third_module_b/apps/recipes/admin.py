from django.contrib import admin
from django.forms.models import BaseInlineFormSet
from django.core.exceptions import ValidationError
from .models import Category, Ingredient, RecipeIngredient, RecipeImage, Recipe

admin.site.register(Category)
admin.site.register(Ingredient)
admin.site.register(RecipeIngredient)
admin.site.register(RecipeImage)

class RecipeIngredientInlineFormset(BaseInlineFormSet):
  def clean(self):
    super().clean()

    active_ingredients = 0
    for form in self.forms:
      if form.cleaned_data and not form.cleaned_data.get("DELETE", False):
        active_ingredients += 1

    if active_ingredients < 1:
      raise ValidationError("Recipe must have at least 1 ingredient")

class RecipeIngredientInline(admin.TabularInline):
  model = RecipeIngredient
  extra = 0
  formset = RecipeIngredientInlineFormset

class RecipeImageInlineFormset(BaseInlineFormSet):
  def clean(self):
    super().clean()

    active_images = 0
    active_default_images = 0

    for form in self.forms:
      if form.cleaned_data and not form.cleaned_data.get("DELETE", False):
        active_images += 1

        if form.cleaned_data.get("is_default"):
          active_default_images += 1

    if active_images < 2:
      raise ValidationError("Recipe must have at least 2 images")

    if active_default_images != 1:
      raise ValidationError("Recipe must have 1 default image")

class RecipeImageInline(admin.TabularInline):
  model = RecipeImage
  extra = 0
  readonly_fields = ("thumbnail",)
  formset = RecipeImageInlineFormset

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
  inlines = [RecipeIngredientInline, RecipeImageInline]