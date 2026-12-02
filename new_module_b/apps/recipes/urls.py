from django.urls import path
from .views import recipes_view, recipe_view

urlpatterns = [
  path("recipes/", recipes_view, name="recipes_list"),
  path("recipes/<int:id>", recipe_view, name="recipes_list")
]