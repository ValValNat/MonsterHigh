from .models import Actividad, Personaje, Aula, Inscripcion, PerfilAlumno
from django.utils import timezone
from django.contrib.auth import get_user_model

#------------------------------CREAR PERSONAJES----------------------------------------------------------
p1=Personaje.objects.create(nombre="Draculaura",procedencia="Rumania", poder_especial="Inmortalidad",
                            especie=Personaje.Especie.VAMPIRO, fecha_incorporacion="2015-03-30",
                            popularidad=Personaje.Popularidad.SUPERESTRELLA)

p2=Personaje.objects.create(nombre="Clawdeen",procedencia="Eslovenia", poder_especial="Regeneración",
                            especie=Personaje.Especie.LOBO, fecha_incorporacion="2016-01-01",
                            popularidad=Personaje.Popularidad.SUPERESTRELLA)

p3 = Personaje.objects.create(nombre="Cleo", procedencia="Egipto", poder_especial="Controlar las arenas",
                            especie=Personaje.Especie.MOMIA, fecha_incorporacion="2015-05-20",
                            popularidad=Personaje.Popularidad.MUY_POPULAR)

p4 = Personaje.objects.create(nombre="Lagoona", procedencia="Gran Barrera de Coral", poder_especial="Controlar el agua",
                            especie=Personaje.Especie.SIRENA, fecha_incorporacion="2016-04-12",
                            popularidad=Personaje.Popularidad.SUPERESTRELLA)

p5 = Personaje.objects.create(nombre="Ghoulia", procedencia="Estados Unidos", poder_especial="Inteligencia extraordinaria",
                            especie=Personaje.Especie.ZOMBI, fecha_incorporacion="2015-09-18",
                            popularidad=Personaje.Popularidad.POPULAR)

p6 = Personaje.objects.create(nombre="Spectra", procedencia="Mundo fantasmal", poder_especial="Atravesar paredes",
                            especie=Personaje.Especie.FANTASMA, fecha_incorporacion="2016-07-22",
                            popularidad=Personaje.Popularidad.MUY_POPULAR)

p7 = Personaje.objects.create(nombre="Deuce", procedencia="Grecia", poder_especial="Convertir en piedra",
                            especie=Personaje.Especie.GORGONA, fecha_incorporacion="2015-11-03",
                            popularidad=Personaje.Popularidad.POPULAR)

p8 = Personaje.objects.create(nombre="Abbey", procedencia="Himalaya", poder_especial="Controlar el hielo",
                            especie=Personaje.Especie.YETI, fecha_incorporacion="2016-02-14",
                            popularidad=Personaje.Popularidad.MUY_POPULAR)

#------------------------------CREAR AULAS-------------------------------------------------------
a1 = Aula.objects.create(nombre="Sala Brillante", ubicacion="Sótano", aforo=30)

a2 = Aula.objects.create(nombre="Conciertos", ubicacion="Ático", aforo=150)

a3 = Aula.objects.create(nombre="Disco", ubicacion="Planta 1, 4B")

#------------------------------CREAR ACTIVIDADES-------------------------------------------------

actividad_1=Actividad.objects.create(nombre="Taller de costura", fecha_hora="2026-11-29 17:30:00", duracion=200, 
    descripcion="Aprenderemos las bases de la costura sin patrones", precio=10.00, aula=a2, plazas_disponibles=50)
actividad_1.personajes.add(p1, p2, p3)

actividad_2=Actividad.objects.create(nombre="Festival de poesía", fecha_hora="2026-12-5 19:00:00", duracion=500, 
    descripcion="Recitales de poesía varios", precio=1.00, aula=a1, plazas_disponibles=100 )
actividad_2.personajes.add(p4, p5, p6)
actividad_3=Actividad.objects.create(nombre="Clases de canto", fecha_hora="2026-12-5 19:00:00", duracion=500, 
    descripcion="Clases básicas de vocalización", precio=15.00, aula=a2, plazas_disponibles=15 )
actividad_3.personajes.add(p7, p8)
#--------------------------CREAR USUARIOS-------------------------------------------
Usuario=get_user_model()
usuario1 = Usuario.objects.create_user(username="carlos", password="carlos", email="carlos@gmail.com", first_name="Carlos", last_name="")
usuario2 = Usuario.objects.create_user(username="lucia", password="lucia", email="lucia@gmail.com", first_name="Lucía", last_name="")
usuario3 = Usuario.objects.create_user(username="pablo", password="pablo", email="pablo@gmail.com", first_name="Pablo", last_name="")
usuario4 = Usuario.objects.create_user(username="marta", password="marta", email="marta@gmail.com", first_name="Marta", last_name="")
usuario5 = Usuario.objects.create_user(username="daniel", password="daniel", email="daniel@gmail.com", first_name="Daniel", last_name="")
usuario6 = Usuario.objects.create_user(username="elena", password="elena", email="elena@gmail.com", first_name="Elena", last_name="")
usuario7 = Usuario.objects.create_user(username="alejandro", password="alejandro", email="alejandro@gmail.com", first_name="Alejandro", last_name="")
usuario8 = Usuario.objects.create_user(username="sara", password="sara", email="sara@gmail.com", first_name="Sara", last_name="")
#--------------------------------CREAR PERFILES-------------------------------------
pf_1=PerfilAlumno.objects.create(usuario=usuario1, codigo_alumno="1", telefono="666", fecha_nacimiento="2002-09-30", localidad="Castlevania")
pf_2=PerfilAlumno.objects.create(usuario=usuario2, codigo_alumno="2", telefono="666", fecha_nacimiento="2002-09-30", localidad="Murcia")
pf_3=PerfilAlumno.objects.create(usuario=usuario3, codigo_alumno="3", telefono="666", fecha_nacimiento="2002-09-30", localidad="Atenas")
pf_4=PerfilAlumno.objects.create(usuario=usuario4, codigo_alumno="4", telefono="666", fecha_nacimiento="2002-09-30", localidad="New York")
pf_5=PerfilAlumno.objects.create(usuario=usuario5, codigo_alumno="5", telefono="666", fecha_nacimiento="2002-09-30", localidad="Castlevania")

#---------------------CREAR INSCRIPCIONES---------------------------------------------------------
i_1=Inscripcion.objects.create(localizador="001", usuario=usuario1, actividad=actividad_1, num_plazas=3, importe_total=30.00, estado=Inscripcion.Estado.CONFIRMADA)
i_2 = Inscripcion.objects.create(localizador="002", usuario=usuario2, actividad=actividad_1, num_plazas=2, importe_total=20.00, estado=Inscripcion.Estado.CANCELADA)
i_3 = Inscripcion.objects.create(localizador="003", usuario=usuario3, actividad=actividad_2, num_plazas=4, importe_total=4.00, estado=Inscripcion.Estado.CONFIRMADA)
i_4 = Inscripcion.objects.create(localizador="004", usuario=usuario4, actividad=actividad_3, num_plazas=1, importe_total=15.00, estado=Inscripcion.Estado.CANCELADA)
i_5 = Inscripcion.objects.create(localizador="005", usuario=usuario5, actividad=actividad_1, num_plazas=5, importe_total=50.00, estado=Inscripcion.Estado.CONFIRMADA)
i_6 = Inscripcion.objects.create(localizador="006", usuario=usuario6, actividad=actividad_2, num_plazas=2, importe_total=2.00, estado=Inscripcion.Estado.CANCELADA)
i_7 = Inscripcion.objects.create(localizador="007", usuario=usuario7, actividad=actividad_3, num_plazas=3, importe_total=45.00, estado=Inscripcion.Estado.CONFIRMADA)
i_8 = Inscripcion.objects.create(localizador="008", usuario=usuario8, actividad=actividad_1, num_plazas=1, importe_total=10.00, estado=Inscripcion.Estado.CONFIRMADA)
i_9 = Inscripcion.objects.create(localizador="009", usuario=usuario1, actividad=actividad_2, num_plazas=6, importe_total=6.00, estado=Inscripcion.Estado.CONFIRMADA)
i_10 = Inscripcion.objects.create(localizador="010", usuario=usuario3, actividad=actividad_3, num_plazas=2, importe_total=30.00, estado=Inscripcion.Estado.CANCELADA)

p_actual=Personaje.objects.filter(id=1)
actividad_actual=Actividad.objects.filter(id=1)
actividad_actual.precio=60.00
actividad_actual.save()
p_eliminado=Personaje.objects.filter(nombre="Abbey")
p_eliminado.delete()
total_personajes=Personaje.objects.count()
total_inscripciones_canceladas=Inscripcion.objects.filter(estado=Inscripcion.Estado.CANCELADA)
hay_vampiros=Personaje.objects.filter(especie=Personaje.Especie.VAMPIRO).exists()

