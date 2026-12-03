from django.db import models
from apps.users.models import User
from apps.recipes.models import Recipe

class Order(models.Model):
  class PaymentStatus(models.TextChoices):
    PAID = "Оплачено", "Оплачено"
    WAIT = "Не оплачено", "Не оплачено"
    ERROR = "Ошибка оплаты", "Ошибка оплаты"
    TIMEOUT = "Истекло время на оплату", "Истекло время на оплату"

  user = models.ForeignKey(User, verbose_name="Покупатель", on_delete=models.CASCADE, related_name="orders")
  recipe = models.ForeignKey(Recipe, verbose_name="Рецепт", on_delete=models.CASCADE, related_name="orders")
  price = models.DecimalField("Стоимость", decimal_places=2, max_digits=10, blank=True)
  payment_status = models.CharField("Статус оплаты", choices=PaymentStatus.choices, max_length=32, default=PaymentStatus.WAIT)

  def save(self, **kwargs):
    if self.price is None and self.recipe:
      self.price = self.recipe.price

    super().save(**kwargs)