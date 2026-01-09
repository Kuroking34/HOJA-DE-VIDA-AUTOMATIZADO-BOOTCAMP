from django.shortcuts import render
from .models import Datospersonales


def cv_automatico(request):

    perfil = Datospersonales.objects.filter(perfilactivo=True).first()

    if not perfil:
        return render(request, "cv.html", {"perfil": None})

    experiencias = perfil.experiencias.all()
    cursos = perfil.cursos.all()
    reconocimientos = perfil.reconocimientos.all()
    productos_academicos = perfil.productos_academicos.all()
    productos_laborales = perfil.productos_laborales.all()

    context = {
        "perfil": perfil,
        "experiencias": experiencias,
        "cursos": cursos,
        "reconocimientos": reconocimientos,
        "productos_academicos": productos_academicos,
        "productos_laborales": productos_laborales,
        "permitir_impresion": perfil.permitir_impresion,  # ✅
    }

    return render(request, "cv.html", context)
