from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator
from django.core.exceptions import ValidationError
from .validators import validate_recipe_image_image

class Category(models.Model):
  name = models.CharField("Название", max_length=40, unique=True)

  def to_dict(self) -> dict:
    return {
      "id": self.id,
      "name": self.name
    }

  def __str__(self):
    return self.name

class Step(models.Model):
  name = models.CharField("Название", max_length=40)
  description = models.CharField("Описание", max_length=255)

  def to_dict(self) -> dict:
    return {
      "id": self.id,
      "name": self.name,
      "description": self.description,
    }

  def __str__(self):
    return self.name

class Ingredient(models.Model):
  class Unit(models.TextChoices):
    UNIT = "u", "Шт"
    LITER = "l", "Л"
    KILOGRAM = "kg", "Кг"
    MILLIGRAM = "ml", "Мг"
    TABLE_SPOON = "ts", "Ст.л."

  name = models.CharField("Название", max_length=20, unique=True)
  unit = models.CharField("Единица измерения", max_length=5, choices=Unit.choices)

  def to_dict(self) -> dict:
    return {
      "id": self.id,
      "name": self.name,
      "unit": self.unit,
    }

  def __str__(self):
    return f"{self.name} ({self.get_unit_display()})"

class Recipe(models.Model):
  class Difficulty(models.TextChoices):
    EASY = "Easy", "Легко"
    MEDIUM = "Med", "Средне"
    Hard = "Hard", "Сложно"

  name = models.CharField("Название", max_length=20)
  description = models.CharField("Описание", max_length=250, validators=[MinLengthValidator(50, "Длина описания должна быть от 50 символов")])
  preparation_time = models.PositiveIntegerField("Время приготовления (м)")
  difficulty = models.CharField("Сложность", max_length=4, choices=Difficulty.choices)
  category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name="Категория", related_name="recipes")
  price = models.DecimalField("Цена", decimal_places=2, max_digits=10, validators=[MinValueValidator(100, "Цена рецепта должна быть больше 100")])
  ingredients = models.ManyToManyField(Ingredient, verbose_name="Ингредиенты", related_name="recipes")
  steps = models.ManyToManyField(Step, verbose_name="Шаги", related_name="recipes")

  def to_dict(self) -> dict:
    return {
      "id": self.id,
      "name": self.name,
      "description": self.description,
      "preparation_time": self.preparation_time,
      "difficulty": self.get_difficulty_display(),
      "price": self.price,
      "category": self.category.to_dict(),
      "images": [image.to_dict() for image in self.images.all()],
      "ingredients": [ingredient.to_dict() for ingredient in self.ingredients.all()],
      "steps": [step.to_dict() for step in self.steps.all()],
    }

  def __str__(self):
    return self.name

class RecipeImage(models.Model):
  recipe = models.ForeignKey(Recipe, verbose_name="Рецепт", on_delete=models.CASCADE, related_name="images")
  image = models.ImageField(upload_to="recipes/", validators=[validate_recipe_image_image])

  def to_dict(self) -> dict:
    return {
      "id": self.id,
    }

  def __str__(self):
    return f"{self.recipe.name} image"