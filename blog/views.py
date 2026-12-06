from django.shortcuts import render
from django.http import HttpResponse


def hello(request):
    message = "Привет, шаблонизатор!"
    context = {'message': message}
    return render(request, 'blog/index.html', context)
