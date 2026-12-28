from django.db import models
from apps.recipes.models import Recipe

class Step(models.Model):
  title = models.CharField("Title", max_length=40)
  description = models.CharField("Description", max_length=255)
  order = models.PositiveIntegerField("Order")

  recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name="steps")

  def to_dict(self) -> dict:
    return {"id": self.id,
            "title": self.title,
            "description": self.description,
            "order": self.order,}

  def __str__(self):
    return f"{self.recipe.title} step {self.order}"