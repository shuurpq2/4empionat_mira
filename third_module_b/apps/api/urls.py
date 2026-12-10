from django.urls import path
from .auth import AuthView

app_name = "api"
API_PREFIX = "recipe-api/"

urlpatterns = [
  path("auth/", AuthView.as_view(), name="auth"),
]