from django.urls import path
from .core import PingView
from .auth import AuthView

app_name = "api"
API_PREFIX = "recipe-api/"

urlpatterns = [
  path("ping/", PingView.as_view(), name="ping"),
  path("auth/", AuthView.as_view(), name="auth"),
]