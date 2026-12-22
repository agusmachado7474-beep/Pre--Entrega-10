from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Post
from .forms import PostForm

def gestion_posts(request):
    publicados = Post.objects.filter(estado=Post.Estado.PUBLICADO)
    borradores = Post.objects.filter(estado=Post.Estado.BORRADOR)
    archivados = Post.objects.filter(estado=Post.Estado.ARCHIVADO)

    return render(request, 'posts/gestion_posts.html', {
        'publicados': publicados,
        'borradores': borradores,
        'archivados': archivados
    })
    return render(request, 'posts/gestion_posts.html', {
        'posts': posts
    })
def lista_posts(request):
    posts = Post.objects.all()
    print("ESTOY EJECUTANDO LISTA_POSTS", posts.count())
    return render(request, 'posts/lista_posts.html', {'posts': posts}) 

def inicio(request):
    return render(request, 'posts/inicio.html')

def acerca(request):
    return render(request, 'posts/acerca.html')


def detalle_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    return render(request, "posts/detalle_post.html", {
        "post": post
    })


def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista_posts')
    else:
        form = PostForm()

    return render(request, 'posts/crear_post.html', {'form': form})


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

    return render(request, 'posts/borrar_post.html', {'post': post}) 

