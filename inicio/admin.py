from django.contrib import admin
from .models import Repuesto,ImagenRepuesto


class ImagenRepuestoInline(admin.TabularInline):
    model = ImagenRepuesto
    extra = 3

@admin.register(Repuesto)
class RepuestoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'marca', 'precio', 'stock') # Columnas que verás en la lista
    inlines = [ImagenRepuestoInline]