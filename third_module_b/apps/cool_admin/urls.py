from django.urls import path
from .views import HomeView, ModelsView, ApiView

app_name = "cool_admin"

urlpatterns = [
  path("", HomeView.as_view(), name="home"),
  path("models/", ModelsView.as_view(), name="models"),
  path("api/", ApiView.as_view(), name="api"),
]