from django.db import models
from django.core.validators import MinLengthValidator
from django.core.files.base import ContentFile
from typing import Any
from .helpers import recipe_image_path, recipe_image_thumbnail_path
from .validators import recipe_image_validator
from .consts import RECIPE_IMAGE_THUMBNAIL_WIDTH_PX, RECIPE_IMAGE_THUMBNAIL_HEIGHT_PX, RECIPE_IMAGE_THUMBNAIL_FORMAT
from PIL import Image, ImageOps
from io import BytesIO

class Category(models.Model):
  title = models.CharField("Title", max_length=40, unique=True)

  def to_dict(self) -> dict[str, Any]:
    return {"id": self.id,
            "title": self.title,}

  def __str__(self):
    return self.title

class Ingredient(models.Model):
  title = models.CharField("Title", max_length=20, unique=True)

  def to_dict(self) -> dict[str, Any]:
    return {"id": self.id,
            "title": self.title,}

  def __str__(self):
    return self.title

class RecipeIngredient(models.Model):
  class Unit(models.TextChoices):
    UNIT = "u", "шт"
    LITER = "l", "л"
    KILO = "kg", "кг"
    MILLIGRAM = "mg", "мг"
    TABLE_SPOON = "ts", "ст.л."

  recipe = models.ForeignKey("Recipe", models.CASCADE, related_name="recipe_ingredients")
  ingredient = models.ForeignKey(Ingredient, models.CASCADE)

  quantity = models.FloatField("Quantity")
  unit = models.CharField("Unit", choices=Unit.choices, max_length=8)

  def to_dict(self) -> dict[str, Any]:
    return {**self.ingredient.to_dict(),
            "pivot": {"quantity": self.quantity,
                      "unit": self.get_unit_display()}}

  def __str__(self):
    return f"{self.ingredient} {self.quantity} {self.get_unit_display()}"

class RecipeImage(models.Model):
  image = models.ImageField("Image", upload_to=recipe_image_path, validators=[recipe_image_validator])
  thumbnail = models.ImageField("Thumbnail", upload_to=recipe_image_thumbnail_path, blank=True, null=True)
  is_default = models.BooleanField("Is default", default=False)

  recipe = models.ForeignKey("Recipe", verbose_name="Recipe", on_delete=models.CASCADE, related_name="images")

  def save(self, *args, **kwargs):
    if self.thumbnail and not self.is_default:
      self.remove_thumbnail()

    super().save(*args, **kwargs)

    if self.image and self.is_default and not self.thumbnail:
      self.make_thumbnail()

  def remove_thumbnail(self) -> None:
    self.thumbnail = None

  def make_thumbnail(self) -> None:
    with Image.open(self.image.path) as img:
      if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")

      thumb = ImageOps.pad(img, (RECIPE_IMAGE_THUMBNAIL_WIDTH_PX, RECIPE_IMAGE_THUMBNAIL_HEIGHT_PX), Image.Resampling.LANCZOS, (255, 255, 255))
      thumb_io = BytesIO()
      thumb.save(thumb_io, RECIPE_IMAGE_THUMBNAIL_FORMAT)

      self.thumbnail.save("thumb", ContentFile(thumb_io.getvalue()))

  def to_dict(self) -> dict[str, Any]:
    return {"id": self.id,
            "path": self.image.path,
            "thumbnail": self.thumbnail.path if self.thumbnail else "-",
            "is_default": self.is_default,}

  def __str__(self):
    return f"{self.recipe} image"

class Step(models.Model):
  title = models.CharField("Title", max_length=40)
  description = models.CharField("Description", max_length=255)
  order = models.PositiveSmallIntegerField("Order")

  recipe = models.ForeignKey("Recipe", on_delete=models.CASCADE, related_name="steps")

  def to_dict(self) -> dict:
    return {"id": self.id,
            "title": self.title,
            "description": self.description,
            "order": self.order}

  def __str__(self):
    return f"{self.title}"

class Recipe(models.Model):
  class Difficulty(models.TextChoices):
    EASY = "easy", "Легко"
    MEDIUM = "med", "Средне"
    HARD = "hard", "Сложно"

  title = models.CharField("Title", max_length=20)
  description = models.CharField("Description", validators=[MinLengthValidator(50)], max_length=250)
  cooking_time = models.PositiveIntegerField("Cooking time")
  difficulty = models.CharField("Difficulty", choices=Difficulty.choices, max_length=8)
  price = models.DecimalField("Price", max_digits=10, decimal_places=2)
  created_at = models.DateTimeField("Created at", auto_now_add=True)

  category = models.ForeignKey(Category, verbose_name="Category", on_delete=models.PROTECT)
  ingredients = models.ManyToManyField(Ingredient, through=RecipeIngredient, verbose_name="Ingredients", related_name="recipes")

  @property
  def formatted_cooking_time(self) -> str:
    hours = self.cooking_time // 60
    minutes = self.cooking_time % 60

    formatted_hours = f"{hours} {"час" if hours % 10 == 1 else "часа" if hours % 10 in [2, 3, 4] else "часов"}"
    formatted_minutes = f"{minutes} {"минута" if minutes % 10 == 1 else "минуты" if minutes % 10 in [2, 3, 4] else "минут"}"
    formatted_string = f"{formatted_hours if hours > 0 else ""}{" " + formatted_minutes if minutes > 0 else ""}"

    return formatted_string

  def to_dict(self) -> dict[str, Any]:
    return {"id": self.id,
            "title": self.title,
            "description": self.description,
            "cooking_time": self.cooking_time,
            "difficulty": self.get_difficulty_display(),
            "price": self.price,
            "category": self.category.to_dict(),
            "images": [img.to_dict() for img in self.images.all()],
            "ingredients": [ingredient.to_dict() for ingredient in self.recipe_ingredients.all()],
            "steps": [step.to_dict() for step in self.steps.all()],
            "formatted_time": self.formatted_cooking_time,
            "created_at": self.created_at}

  def __str__(self):
    return self.title