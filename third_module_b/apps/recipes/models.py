from django.db import models
from django.core.validators import MinLengthValidator

class Category(models.Model):
  title = models.CharField("Title", max_length=40, unique=True)

  def __str__(self):
    return self.title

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

  def __str__(self):
    return self.title