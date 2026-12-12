
import uuid

from django.db import models
from models import Post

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

Post.objects.all()