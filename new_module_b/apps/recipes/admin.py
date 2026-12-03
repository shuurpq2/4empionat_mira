from django.contrib import admin
from .models import Category, Step, Ingredient, Recipe, RecipeImage, Pivot
from django.forms.models import BaseInlineFormSet
from django.core.exceptions import ValidationError

admin.site.register(Category)
admin.site.register(Pivot)

class PivotInlineFormset(BaseInlineFormSet):
  def clean(self):
    super().clean()

    active_pivots = 0
    for form in self.forms:
      if form.cleaned_data and not form.cleaned_data.get("DELETE", False):
        active_pivots += 1

    if (active_pivots != 1):
      raise ValidationError("В ингредиенте должна быть одна основа")

class PivotInline(admin.TabularInline):
  model = Pivot
  extra = 1
  max_num = 1
  fields = ["quantity", "unit"]
  formset = PivotInlineFormset

@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
  inlines = [PivotInline]

@admin.register(RecipeImage)
class RecipeImageAdmin(admin.ModelAdmin):
  fieldsets = ((None, {"fields": ("recipe", "image", "thumbnail", "is_default")}),)
  readonly_fields = ("recipe", "thumbnail", "is_default")

class RecipeImageInlineFormset(BaseInlineFormSet):
  def clean(self):
    super().clean()

    active_images_count = 0
    default_images_count = 0
    for form in self.forms:
      if form.cleaned_data and not form.cleaned_data.get("DELETE", False):
        active_images_count += 1

        if form.cleaned_data.get("is_default", False):
          default_images_count += 1

    if active_images_count < 2:
      raise ValidationError("В рецепте должно быть минимум 2 изображения")

    if default_images_count != 1:
      raise ValidationError("В рецепте должно быть одно изображение по умолчанию")

class RecipeImageInline(admin.TabularInline):
  model = RecipeImage
  extra = 1
  fields = ["image", "is_default"]
  formset = RecipeImageInlineFormset

@admin.register(Step)
class StepAdmin(admin.ModelAdmin):
  fieldsets = ((None, {"fields": ("title", "description", "order", "recipe")}),)
  readonly_fields = ("order", "recipe")

class StepInlineFormset(BaseInlineFormSet):
  def clean(self):
    super().clean()

    active_steps = 0
    for form in self.forms:
      if form.cleaned_data and not form.cleaned_data.get("DELETE", False):
        active_steps += 1

    if active_steps < 1:
      raise ValidationError("В рецепте должен быть хотя бы один шаг")

class StepInline(admin.TabularInline):
  model = Step
  extra = 1
  fields = ["title", "description", "order"]
  formset = StepInlineFormset

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
  list_display = ["title"]
  inlines = [RecipeImageInline, StepInline]