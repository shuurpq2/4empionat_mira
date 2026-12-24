from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.forms import Form
from django.http import HttpRequest, JsonResponse
from apps.users.forms import AuthenticationForm

@method_decorator(csrf_exempt, name="dispatch")
class AuthView(View):
  post_form = AuthenticationForm

  def post(self, request: HttpRequest) -> JsonResponse:
    form = AuthenticationForm(request, data=request.POST)
    if form.is_valid():
      return JsonResponse({"token": "1|aBcDeFgHiJkLmNoPqRsTuVwXyZ"}, status=200)
    return JsonResponse({"message": "Invalid data", "errors": form.errors}, status=422)