from django.db import models
from django.contrib.auth.models import User 

# Create your models here.

class Tareas(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=255)
    fecha_limite = models.DateField()
    nombre = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tareas')
    estado_nombre = models.ForeignKey('Estados', on_delete=models.CASCADE, related_name='tareas')

    def __str__(self):
        return self.titulo


class Estados(models.Model):
    estado_nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.estado_nombre
