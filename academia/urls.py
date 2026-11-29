
from django.contrib import admin
from django.urls import path, include
from academia import views

urlpatterns = [
    path('', views.principal, name='principal'),
    path('personajes', views.lista_personajes, name="lista_personajes"),
    path('personajes/<int:personaje_id>', views.detalle_personaje, name="detalle_personaje")

]
