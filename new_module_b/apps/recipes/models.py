from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator
from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage
from .validators import validate_recipe_image_image
from PIL import Image, ImageOps
from io import BytesIO
from pathlib import Path
from django.conf import settings
from .constants import *

class Category(models.Model):
  name = models.CharField("Название", max_length=40, unique=True)

  def __str__(self):
    return self.name

  def to_dict(self) -> dict:
    return {
      "id": self.id,
      "name": self.name
    }

class Ingredient(models.Model):
  title = models.CharField("Название", max_length=20, unique=True)

  def __str__(self):
    return f"{self.title} ({self.pivot.quantity} {self.pivot.unit})"

  def to_dict(self) -> dict:
    return {
      "id": self.id,
      "title": self.title,
      "pivot": self.pivot.to_dict(),
    }

class Pivot(models.Model):
  class Unit(models.TextChoices):
    UNIT = "Шт", "Шт"
    LITER = "Л", "Л"
    KILOGRAM = "Кг", "Кг"
    MILLIGRAM = "Мг", "Мг"
    TABLE_SPOON = "Ст.л.", "Ст.л."

  quantity = models.FloatField("Количество", validators=[MinValueValidator(0, "Количество не может быть меньше нуля")])
  unit = models.CharField("В чем измерять", choices=Unit.choices, max_length=8)
  ingredient = models.OneToOneField(Ingredient, verbose_name="Основа", on_delete=models.CASCADE, related_name="pivot")

  def __str__(self):
    return f"{self.quantity} {self.unit}"

  def to_dict(self) -> dict:
    return {
      "quantity": self.quantity,
      "unit": self.unit,
    }

class Recipe(models.Model):
  class Difficulty(models.TextChoices):
    EASY = "Легко", "Легко"
    MEDIUM = "Средне", "Средне"
    Hard = "Сложно", "Сложно"

  title = models.CharField("Название", max_length=20)
  description = models.CharField("Описание", max_length=250, validators=[MinLengthValidator(50, "Длина описания должна быть от 50 символов")])
  cooking_time = models.PositiveIntegerField("Время приготовления (м)")
  difficulty = models.CharField("Сложность", max_length=8, choices=Difficulty.choices)
  category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name="Категория", related_name="recipes")
  price = models.DecimalField("Цена", decimal_places=2, max_digits=10, validators=[MinValueValidator(100, "Цена рецепта должна быть больше 100")])
  # steps = models.ManyToManyField("Step", verbose_name="Шаги", related_name="recipes")
  ingredients = models.ManyToManyField(Ingredient, verbose_name="Ингредиенты", related_name="recipes")
  created_at = models.DateTimeField("Дата и время создания", auto_now_add=True)

  def __str__(self):
    return self.title

  def to_dict(self) -> dict:
    return {
      "id": self.id,
      "title": self.title,
      "description": self.description,
      "cooking_time": self.cooking_time,
      "difficulty": self.difficulty,
      "price": self.price,
      "category": self.category.to_dict(),
      "images": [image.to_dict() for image in self.images.all()],
      "ingredients": [ingredient.to_dict() for ingredient in self.ingredients.all()],
      "steps": [step.to_dict() for step in self.steps.all()],
      "formatted_time": self.formatted_cooking_time(),
      "created_at": self.created_at,
    }

  def formatted_cooking_time(self) -> str:
    hours = self.cooking_time // 60
    minutes = self.cooking_time % 60

    formatted_hours = f"{hours} {"час" if hours % 10 == 1 else "часа" if hours % 10 in [2, 3, 4] else "часов"}"
    formatted_minutes = f"{minutes} {"минута" if minutes % 10 == 1 else "минуты" if minutes % 10 in [2, 3, 4] else "минут"}"
    formatted_string = f"{formatted_hours if hours > 0 else ""}{" " + formatted_minutes if minutes > 0 else ""}"

    return formatted_string

def recipe_image_path(instance, filename: str) -> str:
  folder_name = f"recipes/{instance.recipe.id}"
  full_path = Path(settings.MEDIA_ROOT) / folder_name

  images_count = 0
  if full_path.exists():
    images_count = sum(1 for item in full_path.iterdir() if item.is_file() and item.name != THUMBNAIL_NAME)

  new_filename = f"image{images_count+1}{Path(filename).suffix}"

  return f"{folder_name}/{new_filename}"

def recipe_thumbnail_path(instance, filename: str) -> str:
  return f"recipes/{instance.recipe.id}/{THUMBNAIL_NAME}"

class OverwriteStorage(FileSystemStorage):
  def get_available_name(self, name, max_length = None):
    if self.exists(name):
      self.delete(name)

    return name

class RecipeImage(models.Model):
  recipe = models.ForeignKey(Recipe, verbose_name="Рецепт", on_delete=models.CASCADE, related_name="images")
  image = models.ImageField(upload_to=recipe_image_path, validators=[validate_recipe_image_image])
  thumbnail = models.ImageField(upload_to=recipe_thumbnail_path, storage=OverwriteStorage, blank=True, null=True)
  is_default = models.BooleanField("Картинка по умолчанию", default=False)

  def __str__(self):
    return f"{self.recipe.title} {Path(self.image.name).stem}"
  
  def to_dict(self) -> dict:
      return {
        "id": self.id,
        "path": self.image.path,
        "thumbnail": self.thumbnail.path if self.thumbnail else "-",
        "is_default": self.is_default,
      }

  def save(self, *args, **kwargs):
    if self.thumbnail and not self.is_default:
      self.remove_thumbnail()

    super().save(*args, **kwargs)

    if self.image and not self.thumbnail and self.is_default:
      self.make_thumbnail()

  def remove_thumbnail(self):
    self.thumbnail = None

  def make_thumbnail(self):
    with Image.open(self.image.path) as img:
      if img.mode in ("RGBA", "P"):
        img.convert("RGB")

      thumb = ImageOps.pad(img, THUMBNAIL_SIZE, Image.Resampling.LANCZOS, color=(255, 255, 255))
      thumb_io = BytesIO()
      thumb.save(thumb_io, THUMBNAIL_FORMAT)

      self.thumbnail.save("thumb", ContentFile(thumb_io.getvalue()))

class Step(models.Model):
  title = models.CharField("Название", max_length=40)
  description = models.CharField("Описание", max_length=255)
  order = models.PositiveIntegerField("Номер")
  recipe = models.ForeignKey(Recipe, verbose_name="Рецепт", on_delete=models.CASCADE, related_name="steps")

  def __str__(self):
    return self.title
  
  def to_dict(self) -> dict:
    return {
      "id": self.id,
      "title": self.title,
      "description": self.description,
      "order": self.order,
    }