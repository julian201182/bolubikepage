from django.db import models

class Repuesto(models.Model):
    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=50)
    categoria = models.CharField(max_length=50) 
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    imagen = models.ImageField(upload_to='repuestos/', null=True, blank=True)
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción del producto")

    def __str__(self):
        return f"{self.nombre} - {self.marca}"

class ImagenRepuesto(models.Model):
    repuesto = models.ForeignKey(Repuesto, related_name='imagenes_adicionales', on_delete=models.CASCADE)
    imagen = models.ImageField(upload_to='repuestos/galeria/')

    class Meta:
        verbose_name = "Imagen adicional"
        verbose_name_plural = "Imágenes adicionales"