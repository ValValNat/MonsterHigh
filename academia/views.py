from django.shortcuts import render, get_object_or_404
from .models import Personaje

# Create your views here.
'''
Las plazas disponibles no pueden ser negativas ni superar el aforo del aula.
'''
def principal(request):
    return render(request, 'inicio.html')

def lista_personajes(request):
    personajes= Personaje.objects.all()
    return render(request, {"personajes": personajes})

def detalle_personaje(request, id_personaje):
    personaje=get_object_or_404(Personaje, id=id_personaje)
    return render(request, {"personaje", personaje})

