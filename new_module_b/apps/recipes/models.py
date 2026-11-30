from django.db import models

class Step(models.Model):
  name = models.CharField("Название", max_length=40)
  Description = models.CharField("Описание", max_length=255)

  def __str__(self):
    return self.name