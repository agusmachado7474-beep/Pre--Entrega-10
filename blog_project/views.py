from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Post
from .forms import PostForm


def inicio(request):
    return render(request, 'posts/inicio.html')


def gestion_posts(request):
    return render(request, 'posts/gestion_posts.html') 



def inicio(request):
    return render(request, 'posts/inicio.html')


def acerca(request):
    return render(request, 'posts/acerca.html')


def lista_posts(request):
    busqueda = request.GET.get("buscar", "")

    posts = Post.objects.filter(estado="publicado")

    if busqueda:
        posts = posts.filter(
            Q(titulo__icontains=busqueda) |
            Q(autor__icontains=busqueda) |
            Q(contenido__icontains=busqueda)
        )

    posts = posts.order_by("-fecha_creacion")

    context = {
        "posts": posts,
        "busqueda": busqueda
    }

    return render(request, "posts/lista_posts.html", context)


def detalle_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    return render(request, "posts/detalle_post.html", {
        "post": post
    })


def crear_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("lista_posts")
    else:
        form = PostForm()

    return render(request, "posts/crear_post.html", {
        "form": form
    })


def editar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)

        if form.is_valid():
            form.save()
            return redirect("lista_posts")
    else:
        form = PostForm(instance=post)

    return render(request, "posts/editar_post.html", {
        "form": form,
        "post": post
    })


def borrar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        post.delete()
        return redirect("lista_posts")

    return render(request, "posts/borrar_post.html", {
        "post": post
    })
