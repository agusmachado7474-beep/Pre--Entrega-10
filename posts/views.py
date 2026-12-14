
from django.shortcuts import render, redirect
from django.db.models import Q
from .models import Post

def inicio(request):
    return render(request, 'posts/inicio.html')


def acerca(request):
    return render(request, 'posts/acerca.html')



def lista_posts(request):
    busqueda = request.GET.get("buscar", "")

    posts = Post.objects.filter(
        estado="publicado"
    ).order_by("-fecha_creacion")

    if busqueda:
        posts = posts.filter(
            Q(titulo__icontains=busqueda) |
            Q(autor__icontains=busqueda) |
            Q(contenido__icontains=busqueda)
        )

    return render(
        request,
        "posts/lista_posts.html",
        {
            "posts": posts,
            "busqueda": busqueda
        }
    )

def gestion_posts(request):

    if not request.user.is_staff:
        return redirect('lista_posts')

    busqueda = request.GET.get("buscar", "")

    publicados = Post.objects.filter(
        estado="publicado"
    ).order_by("-fecha_creacion")

    borradores = Post.objects.filter(
        estado="borrador"
    ).order_by("-fecha_creacion")

    archivados = Post.objects.filter(
        estado="archivado"
    ).order_by("-fecha_creacion")

    if busqueda:
        filtro = (
            Q(titulo__icontains=busqueda) |
            Q(autor__icontains=busqueda) |
            Q(contenido__icontains=busqueda)
        )

        publicados = publicados.filter(filtro)
        borradores = borradores.filter(filtro)
        archivados = archivados.filter(filtro)

    return render(request, "posts/gestion_posts.html", {
        "publicados": publicados,
        "borradores": borradores,
        "archivados": archivados,
        "busqueda": busqueda,
    })
