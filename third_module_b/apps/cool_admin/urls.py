from django.urls import path
from .views import HomeView, ModelsView

app_name = "cool_admin"

urlpatterns = [
  path("", HomeView.as_view(), name="home"),
  path("models/", ModelsView.as_view(), name="models"),
]