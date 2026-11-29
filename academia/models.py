from django.db import models
from django.utils import timezone
from django.conf import settings
from django.core.validators import MinValueValidator


class Personaje (models.Model):
    class Especie(models.TextChoices):
        VAMPIRO= 'VAM', 'Vampiro'
        LOBO='LOB', 'Lobo'
        ZOMBI= 'ZMB', 'Zombie'
        FANTASMA='FTM', 'Fantasma'
        MOMIA='MOA', 'Momia'
        SIRENA='SRN', 'Sirena'
        FRANKENSTEIN= 'FRK', 'Frankestein'
        GORGONA='GRN', 'Gorgona'
        ESQUELETO= 'ESQ', 'Esqueleto'
        YETI='YET', 'Yeti'
        OTROS='OTR', 'Otros'
    
    class Popularidad(models.IntegerChoices):
        IMPOPULAR=1, "Impopular"
        POCO_POPULAR=2, "Poco popular"
        POPULAR=3, "Popular"
        MUY_POPULAR=4, "Muy popular"
        SUPERESTRELLA=5, "Superestrella"
        
    nombre=models.CharField(max_length=100, unique=True)
    procedencia=models.CharField(max_length=100)
    poder_especial=models.CharField(max_length=100)
    especie= models.CharField(max_length=3, choices= Especie.choices, default=Especie.OTROS)
    fecha_incorporacion= models.DateField(default=timezone.now)
    popularidad=models.IntegerField(choices=Popularidad.choices, default=Popularidad.POPULAR)
    activo=models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.nombre}"

class Aula(models.Model):
    nombre=models.CharField(max_length=100, unique=True)
    ubicacion=models.CharField(max_length=100)
    aforo=models.PositiveIntegerField(default=50)
    equipamiento_especial=models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.nombre}"


class PerfilAlumno(models.Model):
    usuario=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,  related_name="perfil") 
    codigo_alumno=models.CharField(max_length=20,unique=True)
    telefono=models.CharField(max_length=15)
    fecha_nacimiento=models.DateField(default="2000-01-01")
    localidad=models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.codigo_alumno}"
    
    
class Actividad(models.Model):
    nombre=models.CharField(max_length=100)
    fecha_hora=models.DateTimeField(default=timezone.now)
    duracion=models.PositiveIntegerField(default=30)   
    descripcion=models.CharField(max_length=100, null=True, blank=True)
    precio=models.DecimalField(max_digits=8, decimal_places=2,default=10.00)
    aula=models.ForeignKey(Aula, on_delete=models.CASCADE, related_name="actividades")
    personajes=models.ManyToManyField(Personaje, related_name="actividades")
    plazas_disponibles=models.PositiveIntegerField(default=50)
    cancelada=models.BooleanField(default=False)
    
    
    def __str__(self):
        return f"{self.nombre}"   
    
class Inscripcion(models.Model):
    class Estado(models.TextChoices):
        CONFIRMADA="CON", "Confirmada"
        CANCELADA="CAN", "Cancelada"
    localizador=models.CharField(max_length=20, unique=True)
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="inscripciones")
    actividad=models.ForeignKey(Actividad, on_delete=models.PROTECT, related_name="inscripciones")
    fecha_inscripcion=models.DateTimeField(default=timezone.now)
    num_plazas=models.PositiveIntegerField(default=1)
    importe_total=models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    estado=models.CharField(max_length=3, choices=Estado.choices, default=Estado.CONFIRMADA)
    #en views debo restar a las plazas cuando haya una inscripción comprobando que si se está moficiando solamente no se reste
    
    def save(self, *args, **kwargs):
        if self.actividad:
            self.importe_total = self.actividad.precio * self.num_plazas
        if self._state.adding and self.estado == self.Estado.CONFIRMADA:
            if self.actividad.plazas_disponibles>=self.num_plazas:
                self.actividad.plazas_disponibles-=self.num_plazas
                self.actividad.save()
            else:
                raise Exception("No quedan plazas, lo sentimos")

        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.localizador}"
    
    
    
 
    
    
    
    
    
    
    