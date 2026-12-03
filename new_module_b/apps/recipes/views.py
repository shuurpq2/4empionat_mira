import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpRequest
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import csrf_exempt
from .models import Recipe
from config.decorators import api_login_required

@require_GET
@csrf_exempt
@api_login_required
def recipes_view(request: HttpRequest) -> JsonResponse:
  recipes = list(Recipe.objects.values())
  return JsonResponse({"recipes": recipes}, status=200)

@require_GET
@csrf_exempt
@api_login_required
def recipe_view(request: HttpRequest, id: int) -> JsonResponse:
  try:
    recipe = Recipe.objects.get(id=id)
    
    return JsonResponse(recipe.to_dict(), status=200)
  except Recipe.DoesNotExist:
    return JsonResponse({"message": "Recipe not found"}, status=404)