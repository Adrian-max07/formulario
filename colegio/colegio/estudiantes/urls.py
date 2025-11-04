from django.urls import path
from .views import lista_estudiantes, crear_estudiante

urlpatterns = [
    path('', lista_estudiantes, name='lista_estudiantes'),
    path('crear/', crear_estudiante, name='crear_estudiante'),
]
