from django.db import models

# Create your models here.
class Cliente(models.Model):
    nombre= models.CharField(max_length=45)
    apellidoP= models.CharField(max_length=45)
    apellidoM= models.CharField(max_length=45)
    email= models.EmailField(max_length=45, blank=True,null=True)
    telefono=models.CharField(max_length=10)

class Producto(models.Model):
    nombre = models.CharField(max_length=30)
    seccion = models.CharField(max_length=30, blank=True,null=True)
    precio = models.FloatField()

class Pedido(models.Model):
    numero = models.IntegerField()
    fecha = models.DateField(blank=True,null=True)
    entregado = models.BooleanField()