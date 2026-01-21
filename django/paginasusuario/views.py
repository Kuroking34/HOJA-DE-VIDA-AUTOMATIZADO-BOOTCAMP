from django.shortcuts import render
# 1. Añade 'Certificado' a las importaciones
from .models import DatosPersonales, ExperienciaLaboral, CursosRealizados, ProductosAcademicos, Certificado

def index(request):
    # Obtenemos el perfil activo
    datos = DatosPersonales.objects.filter(perfil_activo=1).first()
    
    # Obtenemos el resto de datos filtrando por ese perfil
    experiencias = ExperienciaLaboral.objects.filter(perfil=datos, activar_front=True).order_by('-fecha_inicio')
    cursos = CursosRealizados.objects.filter(perfil=datos, activar_front=True).order_by('-fecha_inicio')
    proyectos = ProductosAcademicos.objects.filter(perfil=datos, activar_front=True)
    
    # 2. Obtenemos los certificados vinculados a ese perfil
    # Usamos order_by('-fecha') para que los más recientes salgan primero
    certificados = Certificado.objects.filter(perfil=datos, activar_front=True).order_by('-fecha')

    # 3. Añadimos 'certificados' al diccionario de contexto
    context = {
        'datos': datos,
        'experiencias': experiencias,
        'cursos': cursos,
        'proyectos': proyectos,
        'certificados': certificados, # <--- Importante pasarlo al HTML
    }
    return render(request, 'paginasusuario/index.html', context)