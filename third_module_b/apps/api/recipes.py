from django.views import View
from django.http import HttpRequest, JsonResponse
from apps.recipes.models import Recipe

class RecipesView(View):
  def get(self, request: HttpRequest) -> JsonResponse:
    page = int(request.GET.get("page", 1))
    per_page = int(request.GET.get("per_page", 5))
    offset = (page-1)*per_page

    QUERY_FILTER_DICT = {"category_id": "category_id", "difficulty": "difficulty",
                         "time_min": "cooking_time__gte", "time_max": "cooking_time__lte",
                         "price_min": "price__gte", "price_max": "price__lte"}
    filter_dict = {QUERY_FILTER_DICT.get(query): value for query, value in request.GET.items() if QUERY_FILTER_DICT.get(query, None) is not None}

    QUERY_SORT_DICT = {"newest_asc": "created_at", "newest_desc": "-created_at",
                       "time_asc": "cooking_time", "time_desc": "-cooking_time"}

    processed_recipes = Recipe.objects.filter(**filter_dict).order_by(QUERY_SORT_DICT.get(request.GET.get("sort", None), "id")).all()
    recipes = processed_recipes[offset:offset+per_page]

    return JsonResponse({"current_page": page,
                         "data": [recipe.to_dict() for recipe in recipes]})