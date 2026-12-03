import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpRequest
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import csrf_exempt
from .models import Recipe
from config.decorators import api_login_required
from math import ceil

def get_nth_page_url(request: HttpRequest, n: int) -> str:
  result = f"{request.get_host()}{request.get_full_path()}"
  
  page_query_index = result.find("?page")
  if page_query_index == -1:
    page_query_index = result.find("&page")

  if page_query_index == -1:
    result += f"?page={n}" if not "?" in result else f"&page={n}"
  else:
    page_query_value_start = page_query_index + 6
    page_query_value_end = result.find("&", page_query_value_start)
    page_query_value_end = len(result)-1 if page_query_value_end == -1 else page_query_value_end
    result = result[:page_query_value_start] + str(n) + result[page_query_value_end+1:]

  return result

@require_GET
@csrf_exempt
@api_login_required
def recipes_view(request: HttpRequest) -> JsonResponse:
  page = int(request.GET.get("page", 1))
  per_page = int(request.GET.get("per_page", 5))
  offset = (page-1)*per_page

  QUERY_FILTER_DICT = {"category_id": "category_id", "difficulty": "difficulty",
                       "time_min": "cooking_time__gte", "time_max": "cooking_time__lte",
                       "price_min": "price__gte", "price_max": "price__lte"}
  filter_dict = {QUERY_FILTER_DICT.get(query): value for query, value in request.GET.items() if QUERY_FILTER_DICT.get(query, None) is not None}

  QUERY_SORT_DICT = {"newest_asc": "created_at",  "newest_desc": "-created_at",
                     "time_asc": "cooking_time", "time_desc": "-cooking_time"}

  processed_recipes_query_set = Recipe.objects.filter(**filter_dict).order_by(QUERY_SORT_DICT.get(request.GET.get("sort", None), None) or "id").all()
  recipes = list(r.to_dict() for r in processed_recipes_query_set[offset:offset+per_page])

  last_page = ceil(len(processed_recipes_query_set) / per_page)

  return JsonResponse({"page": page,
                       "data": recipes,
                       "first_page_url": get_nth_page_url(request, 1),
                       "last_page": last_page,
                       "last_page_url": get_nth_page_url(request, last_page or 1),
                       "next_page_url": get_nth_page_url(request, page+1),
                       "path": request.get_host() + request.get_full_path()[:request.get_full_path().rfind("/")],
                       "per_page": per_page,
                       "prev_page_url": get_nth_page_url(request, page-1) if page-1 > 0 else "null",
                       "total": len(processed_recipes_query_set),}, status=200)

@require_GET
@csrf_exempt
@api_login_required
def recipe_view(request: HttpRequest, id: int) -> JsonResponse:
  try:
    recipe = Recipe.objects.get(id=id)

    return JsonResponse(recipe.to_dict(), status=200)
  except Recipe.DoesNotExist:
    return JsonResponse({"message": "Recipe not found"}, status=404)