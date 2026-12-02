import json
from django.shortcuts import render
from django.http import JsonResponse, HttpRequest
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import csrf_exempt
from .models import Recipe
from config.decorators import api_login_required

@require_GET
@csrf_exempt
@api_login_required
def recipes_list(request: HttpRequest) -> JsonResponse:
  recipes = list(Recipe.objects.values())
  return JsonResponse({"recipes": recipes}, status=200)