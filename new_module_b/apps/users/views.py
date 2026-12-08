import json
from django.shortcuts import render
from django.views import View
from django.http import JsonResponse, HttpRequest, HttpResponse
from config.decorators import api_login_required
from django.utils.decorators import method_decorator
from apps.recipes.models import Recipe

@method_decorator(api_login_required, name="dispatch")
class FavoritesView(View):
  def post(self, request: HttpRequest) -> JsonResponse:
    body = json.loads(request.body)
    user = request.user
    recipe_id = body.get("recipe_id", 0)

    try:
      recipe =  Recipe.objects.get(id=recipe_id)
      if recipe in user.favorite_recipes.all():
        response = JsonResponse({"message": "Recipe alredy in favorites"}, status=409)
      else:
        user.favorite_recipes.add(recipe)
        response = JsonResponse({"success": True, "message": "Recipe added to favorites"}, status=201)

      return response
    except Recipe.DoesNotExist:
      return JsonResponse({"message": "Recipe not found"}, status=404)

  def delete(self, request: HttpRequest, recipe_id: int = None) -> JsonResponse:
    user = request.user

    try:
      recipe =  Recipe.objects.get(id=recipe_id)
      if recipe not in user.favorite_recipes.all():
        response = JsonResponse({"message": "Favorite not found"}, status=404)
      else:
        user.favorite_recipes.remove(recipe)
        response = JsonResponse({"success": True, "message": "Recipe removed from favorites"}, status=200)

      return response
    except Recipe.DoesNotExist:
      return JsonResponse({"message": "Recipe not found"}, status=404)

  def get(self, request: HttpRequest) -> HttpResponse:
    return HttpResponse("<button id='addBtn' onClick='onAddBtnClick()'>add</button> <input type='number' id='rid'><button id='deleteBtn' onClick='onDeleteBtnClick()'>delete</button>"
    "<script>" \
    "let idInp = document.getElementById('rid');" \
    "const onAddBtnClick = async() => {const response = await fetch('http://127.0.0.1:8000/recipe-api/favorites', {method: 'POST', headers: {'Content-type': 'application/json', 'X-CSRFToken': 'E0mLTnVqyed3ayJnmuuREJcBT31PCIs7'}, body: JSON.stringify({recipe_id: idInp.value})}); console.log(await response.json())};" \
    "const onDeleteBtnClick = async() => {const response = await fetch(`http://127.0.0.1:8000/recipe-api/favorites/${idInp.value}`, {method: 'DELETE', headers: {'Content-type': 'application/json', 'X-CSRFToken': 'E0mLTnVqyed3ayJnmuuREJcBT31PCIs7'}}); console.log(await response.json())};" \
    "</script>")