from django.shortcuts import render
from django.http import HttpResponse

from .models import Datospersonales


# ==========================================
# VISTA PRINCIPAL (CV NORMAL)
# ==========================================
def cv_automatico(request):

    perfil = Datospersonales.objects.filter(perfilactivo=True).first()

    if not perfil:
        return render(request, "cv.html", {"perfil": None})

    context = {
        "perfil": perfil,

        "educaciones": perfil.educaciones.filter(activarparaqueseveaenfront=True),
        "experiencias": perfil.experiencias.filter(activarparaqueseveaenfront=True),
        "cursos": perfil.cursos.filter(activarparaqueseveaenfront=True),
        "reconocimientos": perfil.reconocimientos.filter(activarparaqueseveaenfront=True),
        "productos_academicos": perfil.productos_academicos.filter(activarparaqueseveaenfront=True),
        "productos_laborales": perfil.productos_laborales.filter(activarparaqueseveaenfront=True),

        "permitir_impresion": perfil.permitir_impresion,
    }

    return render(request, "cv.html", context)


# ==========================================
# 🖨 IMPRIMIR HOJA DE VIDA (HTML)
# ==========================================
def imprimir_hoja_vida(request):

    perfil = Datospersonales.objects.filter(perfilactivo=True).first()

    if not perfil:
        return HttpResponse("Perfil no encontrado", status=404)

    if not perfil.permitir_impresion:
        return HttpResponse("No autorizado", status=403)

    context = {
        "perfil": perfil,

        "educaciones": perfil.educaciones.filter(activarparaqueseveaenfront=True),
        "experiencias": perfil.experiencias.filter(activarparaqueseveaenfront=True),
        "cursos": perfil.cursos.filter(activarparaqueseveaenfront=True),
        "reconocimientos": perfil.reconocimientos.filter(activarparaqueseveaenfront=True),
        "productos_academicos": perfil.productos_academicos.filter(activarparaqueseveaenfront=True),
        "productos_laborales": perfil.productos_laborales.filter(activarparaqueseveaenfront=True),

        "permitir_impresion": True,
    }

    return render(request, "cv.html", context)

