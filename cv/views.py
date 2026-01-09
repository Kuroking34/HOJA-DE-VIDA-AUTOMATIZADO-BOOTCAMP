from django.shortcuts import render
from django.http import HttpResponse
from PyPDF2 import PdfMerger
import io
import requests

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
        "experiencias": perfil.experiencias.all(),
        "cursos": perfil.cursos.all(),
        "reconocimientos": perfil.reconocimientos.all(),
        "productos_academicos": perfil.productos_academicos.all(),
        "productos_laborales": perfil.productos_laborales.all(),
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

    return render(
        request,
        "cv.html",
        {
            "perfil": perfil,
            "experiencias": perfil.experiencias.all(),
            "cursos": perfil.cursos.all(),
            "reconocimientos": perfil.reconocimientos.all(),
            "productos_academicos": perfil.productos_academicos.all(),
            "productos_laborales": perfil.productos_laborales.all(),
            "permitir_impresion": True,
        },
    )


# ==========================================
# 📎 IMPRIMIR CERTIFICADOS (PDF UNIFICADO)
# ==========================================
def imprimir_certificados(request):

    perfil = Datospersonales.objects.filter(perfilactivo=True).first()

    if not perfil:
        return HttpResponse("Perfil no encontrado", status=404)

    if not perfil.permitir_impresion:
        return HttpResponse("No autorizado", status=403)

    merger = PdfMerger()
    hay_pdf = False  # bandera segura

    def agregar_pdf(filefield):
        """
        Soporta:
        - Local (FileSystemStorage) usando .path
        - Azure Blob Storage usando .url
        """
        nonlocal hay_pdf
        try:
            # LOCAL
            if hasattr(filefield, "path"):
                merger.append(filefield.path)
            # AZURE / STORAGE REMOTO
            else:
                response = requests.get(filefield.url)
                response.raise_for_status()
                merger.append(io.BytesIO(response.content))

            hay_pdf = True
        except Exception as e:
            print("Error al agregar PDF:", e)

    # EXPERIENCIA LABORAL
    for exp in perfil.experiencias.all():
        if exp.certificado_pdf:
            agregar_pdf(exp.certificado_pdf)

    # CURSOS
    for curso in perfil.cursos.all():
        if curso.certificado_pdf:
            agregar_pdf(curso.certificado_pdf)

    # RECONOCIMIENTOS
    for rec in perfil.reconocimientos.all():
        if rec.certificado_pdf:
            agregar_pdf(rec.certificado_pdf)

    # PRODUCTOS ACADÉMICOS
    for prod_ac in perfil.productos_academicos.all():
        if prod_ac.certificado_pdf:
            agregar_pdf(prod_ac.certificado_pdf)

    # PRODUCTOS LABORALES
    for prod_lab in perfil.productos_laborales.all():
        if prod_lab.certificado_pdf:
            agregar_pdf(prod_lab.certificado_pdf)

    if not hay_pdf:
        return HttpResponse("No hay certificados para imprimir")

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = "inline; filename=certificados.pdf"

    merger.write(response)
    merger.close()

    return response
