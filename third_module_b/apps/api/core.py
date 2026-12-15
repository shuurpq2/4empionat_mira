from django.views import View
from django.http import HttpRequest, JsonResponse

class PingView(View):
  def get(self, request: HttpRequest) -> JsonResponse:
    return JsonResponse({"message": "pong"}, status=200)