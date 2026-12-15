from django.views import View
from django.forms import Form
from django.http import HttpRequest, JsonResponse
from apps.users.forms import AuthenticationForm

class AuthView(View):
  post_form = AuthenticationForm

  def post(self, request: HttpRequest) -> JsonResponse:
    return JsonResponse({"message": "success"}, status=200)