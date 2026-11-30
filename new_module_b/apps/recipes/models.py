from django.db import models

class Category(models.Model):
  name = models.CharField("Название", max_length=40, unique=True)

  def __str__(self):
    return self.name

class Step(models.Model):
  name = models.CharField("Название", max_length=40)
  Description = models.CharField("Описание", max_length=255)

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

  def __str__(self):
    return f"{self.name} ({self.get_unit_display()})"