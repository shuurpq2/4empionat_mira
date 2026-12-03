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
  page = int(request.GET.get("page", 1))
  per_page = int(request.GET.get("per_page", 5))
  offset = (page-1)*per_page

  recipes_query_set = Recipe.objects.filter().all()[offset:offset+per_page]

  recipes = list(r.to_dict() for r in recipes_query_set)
  return JsonResponse({"page": page, "data": recipes}, status=200)

@require_GET
@csrf_exempt
@api_login_required
def recipe_view(request: HttpRequest, id: int) -> JsonResponse:
  try:
    recipe = Recipe.objects.get(id=id)

    return JsonResponse(recipe.to_dict(), status=200)
  except Recipe.DoesNotExist:
    return JsonResponse({"message": "Recipe not found"}, status=404)