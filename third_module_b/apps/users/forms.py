from django.contrib.auth.forms import BaseUserCreationForm, AuthenticationForm as BaseAuthenticationForm
from django.contrib.auth import get_user_model

class AuthenticationForm(BaseAuthenticationForm):
  def __init__(self, request = None, *args, **kwargs):
    super().__init__(request, *args, **kwargs)
    for field in self.fields.values():
      field.widget.attrs["class"] = "input form__input"

class UserCreationForm(BaseUserCreationForm):
  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    for field in self.fields.values():
      field.widget.attrs["class"] = "input form__input"

  class Meta:
    model = get_user_model()
    fields = ("email",)