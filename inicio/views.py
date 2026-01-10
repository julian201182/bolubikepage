from django.shortcuts import render
from .models import Repuesto

def home(request):
    buscar = request.GET.get('buscar')
    
    if buscar:
        repuestos = Repuesto.objects.filter(nombre__icontains=buscar)
    else:
        repuestos = Repuesto.objects.all()

    promociones = repuestos.filter(precio_oferta__isnull=False)

    return render(request, 'index.html', {
        'repuestos': repuestos,
        'promociones': promociones,
    })