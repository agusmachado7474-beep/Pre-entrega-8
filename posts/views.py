from django.shortcuts import render

# Create your views here.

from django.shortcuts import render


def inicio(request):
    return render(request, 'posts/inicio.html')


def acerca(request):
    return render(request, 'posts/acerca.html')