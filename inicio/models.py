from django.db import models

class Repuesto(models.Model):
    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=50)
    categoria = models.CharField(max_length=50) # Ejemplo: Cadena, Piñón, Pastillas
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    imagen = models.ImageField(upload_to='repuestos/', null=True, blank=True)
    

    def __str__(self):
        return f"{self.nombre} - {self.marca}"