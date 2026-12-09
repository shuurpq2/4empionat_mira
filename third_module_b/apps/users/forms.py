from django.contrib.auth.forms import BaseUserCreationForm
from django.contrib.auth import get_user_model

class UserCreationForm(BaseUserCreationForm):
  class Meta:
    model = get_user_model()
    fields = ("email",)