from django.shortcuts import render, redirect
from django.views import View
from django.http import HttpRequest, HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import admin
from dataclasses import dataclass, field
from apps.api.urls import API_PREFIX, urlpatterns as api_urlpatterns

@dataclass
class UIModel:
  verbose_name: str

@dataclass
class UIApp:
  verbose_name: str
  models: list[UIModel] = field(default_factory=list)

def get_uiapps() -> list[UIApp]:
  apps: list[UIApp] = []
  
  for model, model_admin in admin.site._registry.items():
    app_verbose_name = model._meta.app_config.verbose_name.upper()
    app = next((a for a in apps if a.verbose_name == app_verbose_name), None)

    if app is None:
      app = UIApp(app_verbose_name)
      apps.append(app)

    model = UIModel(model._meta.verbose_name_plural.capitalize())
    app.models.append(model)

  return apps

class HomeView(View):
  def get(self, request: HttpRequest) -> HttpResponse:
    return redirect("cool_admin:models")

class ModelsView(LoginRequiredMixin, View):
  login_url = "/auth/"

  def get(self, request: HttpRequest) -> HttpResponse:
    apps = get_uiapps()

    context = {"apps": apps}

    return render(request, "cool_admin/models.html", context)

@dataclass
class UIEndpoint:
  url: str
  method: str
  name: str
  form: dict

def get_uiendpoints(request: HttpRequest) -> list[UIEndpoint]:
  endpoints = []
  
  for urlp in api_urlpatterns:
    endpoint_url = request.build_absolute_uri(f"/{API_PREFIX}{urlp.pattern}")
    endpoint_view_class = urlp.callback.view_class
    endpoint_methods = [method for method in View.http_method_names if hasattr(endpoint_view_class, method) and method != "options"]

    for method in endpoint_methods:
      method_form = None
      if hasattr(endpoint_view_class, f"{method}_form"):
        method_form = getattr(endpoint_view_class, f"{method}_form")

      endpoints.append(UIEndpoint(endpoint_url, method, urlp.name.capitalize(), method_form))

  return endpoints

class ApiView(LoginRequiredMixin, View):
  login_url = "/auth/"

  def get(self, request: HttpRequest) -> HttpResponse:
    endpoints = get_uiendpoints(request)

    context = {"endpoints": endpoints}

    return render(request, "cool_admin/api.html", context)