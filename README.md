# Proyecto Django - Blog

## Descripción
Proyecto web desarrollado con Django como continuación del trabajo de los módulos anteriores. Incluye un blog con gestión de publicaciones, permitiendo crear, listar, ver en detalle, editar y eliminar posts. Además, incorpora la carga y visualización de imágenes asociadas a cada publicación.

## Tecnologías utilizadas
- Python
- Django
- HTML
- CSS
- SQLite
- Pillow

## Estructura del proyecto
- `blog_project/`: configuración principal del proyecto.
- `posts/`: aplicación del blog.
- `posts/models.py`: modelo Post.
- `posts/forms.py`: formulario basado en ModelForm para crear y editar publicaciones.
- `posts/views.py`: vistas para gestionar las publicaciones.
- `posts/templates/posts/`: plantillas HTML.
- `posts/static/posts/css/`: hoja de estilos CSS.
- `media/posts/`: directorio donde se almacenan las imágenes subidas por los usuarios.
- `requirements.txt`: dependencias necesarias para ejecutar el proyecto.

## Instalación y ejecución

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/agusmachado7474-beep/Pre--Entrega-10.git
   ```

2. Ingresar a la carpeta del proyecto:
   ```bash
   cd Pre-entrega 10
   ```

3. Crear y activar un entorno virtual:
   ```bash
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

4. Instalar las dependencias:
   ```bash
   py -m pip install -r requirements.txt
   ```

5. Aplicar las migraciones:
   ```bash
   py manage.py migrate
   ```

6. Iniciar el servidor:
   ```bash
   py manage.py runserver
   ```

7. Abrir en el navegador:
   `http://127.0.0.1:8000/`

## Secciones disponibles
- **Inicio:** página principal del blog.
- **Acerca de:** información sobre el proyecto.
- **Publicaciones:** listado y gestión de posts.
- **Detalle de publicación:** visualización del contenido completo y de la imagen asociada, si existe.
- **Crear publicación:** formulario para agregar nuevos posts.
- **Editar publicación:** permite modificar los datos y la imagen de una publicación existente.
- **Eliminar publicación:** permite borrar una publicación mediante una confirmación previa.

## Manejo de imágenes
El proyecto utiliza `ImageField` de Django para permitir la carga de imágenes asociadas a las publicaciones.

- Las imágenes se almacenan en el directorio `media/posts/`.
- El campo `imagen` del modelo `Post` permite adjuntar imágenes de forma opcional.
- Se utiliza Pillow para procesar las imágenes.
- Los formularios permiten subir archivos mediante `multipart/form-data`.
- Las vistas de creación y edición procesan los archivos mediante `request.FILES`.
- `MEDIA_URL` y `MEDIA_ROOT` están configurados en `settings.py` para gestionar los archivos multimedia.
- Durante el desarrollo, el archivo `urls.py` principal permite servir las imágenes almacenadas en el directorio media.

## Modelo Post
Cada publicación contiene los siguientes campos:
- **Título:** título de la publicación.
- **Contenido:** texto del post.
- **Autor:** nombre del autor.
- **Fecha de creación:** fecha en que se creó la publicación.
- **Fecha de actualización:** última modificación del post.
- **Estado:** permite indicar si la publicación está en borrador, publicada o archivada.
- **Imagen:** imagen opcional asociada a la publicación.
