from django.db import models
from django.core.validators import MinLengthValidator

class Category(models.Model):
  title = models.CharField("Title", max_length=40, unique=True)

  def __str__(self):
    return self.title

class Ingredient(models.Model):
  title = models.CharField("Title", max_length=20, unique=True)

  def __str__(self):
    return self.title

class RecipeIngredient(models.Model):
  class IngredientUnit(models.TextChoices):
    UNIT = "u", "шт"
    LITER = "l", "л"
    KILO = "kg", "кг"
    MILLIGRAM = "mg", "мг"
    TABLE_SPOON = "ts", "ст.л."

  recipe = models.ForeignKey("Recipe", models.CASCADE, related_name="recipe_ingredients")
  ingredient = models.ForeignKey(Ingredient, models.CASCADE)

  quantity = models.FloatField("Quantity")
  unit = models.CharField("Unit", choices=IngredientUnit.choices, max_length=8)

  def __str__(self):
    return f"{self.ingredient} {self.quantity} {self.get_unit_display()}"

class Recipe(models.Model):
  class RecipeDifficulty(models.TextChoices):
    EASY = "easy", "Легко"
    MEDIUM = "med", "Средне"
    HARD = "hard", "Сложно"

  title = models.CharField("Title", max_length=20)
  description = models.CharField("Description", validators=[MinLengthValidator(50)], max_length=250)
  cooking_time = models.PositiveIntegerField("Cooking time")
  difficulty = models.CharField("Difficulty", choices=RecipeDifficulty.choices, max_length=8)
  price = models.DecimalField("Price", max_digits=10, decimal_places=2)
  created_at = models.DateTimeField("Created at", auto_now_add=True)

  category = models.ForeignKey(Category, verbose_name="Category", on_delete=models.PROTECT)
  ingredients = models.ManyToManyField(Ingredient, through=RecipeIngredient, verbose_name="Ingredients", related_name="recipes")

  def __str__(self):
    return self.title