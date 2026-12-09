from django.urls import path
from .views import AuthView, RegisterView

app_name = "users"

urlpatterns = [
  path("auth/", AuthView.as_view(), name="auth"),
  path("register/", RegisterView.as_view(), name="register"),
]