from django.views import View
from django.http import HttpRequest, JsonResponse

class AuthView(View):
  def post(self, request: HttpRequest) -> JsonResponse:
    return JsonResponse({"message": "success"}, status=200)