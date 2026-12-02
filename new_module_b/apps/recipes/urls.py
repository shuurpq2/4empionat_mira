from django.urls import path
from .views import recipes_list

urlpatterns = [
  path("recipes/", recipes_list, name="recipes_list")
]