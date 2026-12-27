from django.views import View
from django.http import HttpRequest, JsonResponse
from apps.recipes.models import Recipe

class RecipesView(View):
  def get(self, request: HttpRequest) -> JsonResponse:
    recipes = Recipe.objects.all()

    return JsonResponse({"data": [recipe.to_dict() for recipe in recipes]})