from django.shortcuts import render
from .models import Repuesto

def home(request):
    lista_repuestos = Repuesto.objects.all()
    

    return render(request, 'index.html', {'repuestos': lista_repuestos})