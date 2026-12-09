from django.shortcuts import render
from django.views import View
from django.http import HttpRequest, HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin

class HomeView(LoginRequiredMixin, View):
  login_url = "/auth/"

  def get(self, request: HttpRequest) -> HttpResponse:
    return render(request, "cool_admin/home.html")