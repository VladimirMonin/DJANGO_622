from django.shortcuts import render
from django.http import HttpResponse


def hello(request):
    return HttpResponse("<h1>Привет Django!!!</h1>")
