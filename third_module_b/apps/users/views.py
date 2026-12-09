from django.shortcuts import render, redirect
from django.views import View
from django.http import HttpRequest, HttpResponse
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from .forms import UserCreationForm

class AuthView(View):
  def get(self, request: HttpRequest) -> HttpResponse:
    return render(request, "users/auth.html", {"form": AuthenticationForm()})

  def post(self, request: HttpRequest) -> HttpResponse:
    form = AuthenticationForm(request, data=request.POST)
    if form.is_valid():
      user = form.get_user()
      login(request, user)

      return redirect("cool_admin:home")
    else:
      return render(request, "users/auth.html", {"form": form})

class RegisterView(View):
  def get(self, request: HttpRequest) -> HttpResponse:
    return render(request, "users/register.html", {"form": UserCreationForm()})

  def post(self, request: HttpRequest) -> HttpResponse:
    form = UserCreationForm(data=request.POST)
    if form.is_valid():
      user = form.save()
      login(request, user)

      return redirect("cool_admin:home")
    else:
      return render(request, "users/register.html", {"form": form})