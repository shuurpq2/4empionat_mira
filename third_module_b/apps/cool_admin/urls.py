from django.urls import path
from .views import HomeView

app_name = "cool_admin"

urlpatterns = [
  path("", HomeView.as_view(), name="home")
]