from django.contrib import admin
from django import forms

from .models import (
    Datospersonales,
    Educacion,
    Experiencialaboral,
    Cursosrealizados,
    Reconocimientos,
    Productosacademicos,
    Productoslaborales,
)

# =========================
# CHOICES SOLO ADMIN
# =========================
NIVEL_EDUCACION = [
    ('PRIMARIA', 'Primaria'),
    ('SECUNDARIA', 'Secundaria'),
    ('SUPERIOR', 'Superior'),
    ('POSTGRADO', 'Postgrado'),
]


# =========================
# FORMS
# =========================
class EducacionForm(forms.ModelForm):
    nivel = forms.ChoiceField(choices=NIVEL_EDUCACION)

    class Meta:
        model = Educacion
        fields = "__all__"


# =========================
# ADMIN
# =========================
@admin.register(Datospersonales)
class DatospersonalesAdmin(admin.ModelAdmin):
    list_display = (
        'nombres',
        'apellidos',
        'perfilactivo',
        'permitir_impresion',
    )
    list_editable = ('perfilactivo', 'permitir_impresion')
    list_filter = ('perfilactivo', 'permitir_impresion')
    search_fields = ('nombres', 'apellidos', 'numerocedula')


@admin.register(Educacion)
class EducacionAdmin(admin.ModelAdmin):
    form = EducacionForm
    list_display = (
        'nivel',
        'institucion',
        'titulo_obtenido',
        'perfil',
        'activarparaqueseveaenfront',
        'certificado_pdf',
    )
    list_filter = ('nivel', 'activarparaqueseveaenfront')
    search_fields = ('institucion', 'titulo_obtenido')


@admin.register(Experiencialaboral)
class ExperiencialaboralAdmin(admin.ModelAdmin):
    list_display = (
        'cargodesempenado',
        'nombrempresa',
        'perfil',
        'activarparaqueseveaenfront',
        'certificado_pdf',
    )


@admin.register(Cursosrealizados)
class CursosrealizadosAdmin(admin.ModelAdmin):
    list_display = (
        'nombrecurso',
        'fechainicio',
        'perfil',
        'activarparaqueseveaenfront',
        'certificado_pdf',
    )


@admin.register(Reconocimientos)
class ReconocimientosAdmin(admin.ModelAdmin):
    list_display = (
        'tiporeconocimiento',
        'fechareconocimiento',
        'perfil',
        'activarparaqueseveaenfront',
        'certificado_pdf',
    )


@admin.register(Productosacademicos)
class ProductosacademicosAdmin(admin.ModelAdmin):
    list_display = (
        'nombrerecurso',
        'clasificador',
        'perfil',
        'activarparaqueseveaenfront',
    )


@admin.register(Productoslaborales)
class ProductoslaboralesAdmin(admin.ModelAdmin):
    list_display = (
        'nombreproducto',
        'fechaproducto',
        'perfil',
        'activarparaqueseveaenfront',
    )
