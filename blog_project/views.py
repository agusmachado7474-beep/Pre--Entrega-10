from django.shortcuts import render


def inicio(request):
    return render(request, 'posts/inicio.html')


def gestion_posts(request):
    return render(request, 'posts/gestion_posts.html')