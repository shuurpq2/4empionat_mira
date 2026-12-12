from django.views import View
from django.forms import Form
from django.http import HttpRequest, JsonResponse
from apps.users.forms import AuthenticationForm

def serialize_form(form: type[Form]) -> list:
  serialized_form = []
  form_instance = form()

  for name, field in form_instance.fields.items():
    serialized_form.append(field.label)

  return serialized_form

class AuthView(View):
  post_form = serialize_form(AuthenticationForm)

  def post(self, request: HttpRequest) -> JsonResponse:
    return JsonResponse({"message": "success"}, status=200)