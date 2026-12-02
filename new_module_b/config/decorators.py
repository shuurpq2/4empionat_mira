from typing import Callable
from functools import wraps
from django.http import HttpRequest, JsonResponse

def api_login_required(view_func):
  @wraps(view_func)
  def wrapper(*args, **kwargs):
    request: HttpRequest = args[0]
    if not request.user.is_authenticated:
      return JsonResponse({"message": "Unauthenticated"}, status=401)
    return view_func(*args, **kwargs)
  
  return wrapper