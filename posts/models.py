
import uuid

from django.db import models


def generar_codigo():
    return uuid.uuid4().hex


class Post(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=50)
    contenido = models.CharField(max_length=4000)
    fecha_creacion = models.DateField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    publicado = models.BooleanField(default=False)
    codigo = models.CharField(
        max_length=32,
        unique=True,
        default=generar_codigo
    )

    def __str__(self):
        return f"Post {self.titulo} de {self.autor}" 

    from django.db import models


class Post(models.Model):

    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, default="borrador") 

    auto_now_add=True

    def __str__(self):
        return self.titulo

class Post(models.Model):

    class Estado(models.TextChoices):
        BORRADOR = "borrador", "Borrador"
        PUBLICADO = "publicado", "Publicado"
        ARCHIVADO = "archivado", "Archivado"

    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.BORRADOR
    )

    def __str__(self):
        return self.titulo
    from django.db import models


class Post(models.Model):

    class Estado(models.TextChoices):
        BORRADOR = "borrador", "Borrador"
        PUBLICADO = "publicado", "Publicado"
        ARCHIVADO = "archivado", "Archivado"

    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.BORRADOR
    )

    def __str__(self):
        return self.titulo