from django.urls import path
from .views import FavoritesView

urlpatterns = [
  path("favorites", FavoritesView.as_view()),
  path("favorites/<int:recipe_id>", FavoritesView.as_view()),
]