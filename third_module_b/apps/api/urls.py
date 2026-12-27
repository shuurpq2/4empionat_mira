from django.urls import path
from .core import PingView
from .auth import AuthView, RegisterView
from .recipes import RecipesView

app_name = "api"
API_PREFIX = "recipe-api/"

urlpatterns = [
  path("ping/", PingView.as_view(), name="ping"),
  path("auth/", AuthView.as_view(), name="auth"),
  path("register/", RegisterView.as_view(), name="register"),
  path("recipes/", RecipesView.as_view(), name="recipes"),
]