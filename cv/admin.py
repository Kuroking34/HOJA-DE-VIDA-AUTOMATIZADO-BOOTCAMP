from django.contrib import admin
from django import forms

from .models import (
    Datospersonales,
    Experiencialaboral,
    Cursosrealizados,
    Reconocimientos,
    Productosacademicos,
    Productoslaborales,
)

# =========================
# CHOICES
# =========================

SEXO_CHOICES = [
    ('M', 'Masculino'),
    ('F', 'Femenino'),
]

ESTADO_CIVIL_CHOICES = [
    ('SOLTERO', 'Soltero'),
    ('CASADO', 'Casado'),
]

TIPOS_RECONOCIMIENTO = [
    ('Privado', 'Privado'),
    ('Público', 'Público'),
    ('Académico', 'Académico'),
]

CLASIFICADOR_PRODUCTO = [
    ('ARTICULO', 'Artículo'),
    ('LIBRO', 'Libro'),
]

# =========================
# FORMS
# =========================

class DatospersonalesForm(forms.ModelForm):
    sexo = forms.ChoiceField(choices=SEXO_CHOICES, required=False)
    estadocivil = forms.ChoiceField(choices=ESTADO_CIVIL_CHOICES, required=False)

    class Meta:
        model = Datospersonales
        fields = "__all__"


class ReconocimientosForm(forms.ModelForm):
    tiporeconocimiento = forms.ChoiceField(
        choices=TIPOS_RECONOCIMIENTO,
        required=True
    )

    class Meta:
        model = Reconocimientos
        fields = "__all__"


class ProductosacademicosForm(forms.ModelForm):
    clasificador = forms.ChoiceField(
        choices=CLASIFICADOR_PRODUCTO,
        required=False
    )

    class Meta:
        model = Productosacademicos
        fields = "__all__"


# =========================
# ADMIN
# =========================

@admin.register(Datospersonales)
class DatospersonalesAdmin(admin.ModelAdmin):
    form = DatospersonalesForm
    list_display = (
        'nombres',
        'apellidos',
        'perfilactivo',
        'permitir_impresion',
    )
    list_editable = (
        'perfilactivo',
        'permitir_impresion',
    )
    list_filter = ('perfilactivo', 'permitir_impresion')
    search_fields = ('nombres', 'apellidos', 'numerocedula')


@admin.register(Experiencialaboral)
class ExperiencialaboralAdmin(admin.ModelAdmin):
    list_display = (
        'cargodesempenado',
        'nombrempresa',
        'perfil',
        'activarparaqueseveaenfront',
        'certificado_pdf',  # ✅ SE VE EL PDF
    )
    list_filter = ('activarparaqueseveaenfront',)
    search_fields = ('cargodesempenado', 'nombrempresa')


@admin.register(Cursosrealizados)
class CursosrealizadosAdmin(admin.ModelAdmin):
    list_display = (
        'nombrecurso',
        'fechainicio',
        'perfil',
        'activarparaqueseveaenfront',
        'certificado_pdf',  # ✅
    )
    list_filter = ('activarparaqueseveaenfront',)
    search_fields = ('nombrecurso',)


@admin.register(Reconocimientos)
class ReconocimientosAdmin(admin.ModelAdmin):
    form = ReconocimientosForm
    list_display = (
        'tiporeconocimiento',
        'fechareconocimiento',
        'perfil',
        'activarparaqueseveaenfront',
        'certificado_pdf',  # ✅
    )
    list_filter = ('tiporeconocimiento', 'activarparaqueseveaenfront')


@admin.register(Productosacademicos)
class ProductosacademicosAdmin(admin.ModelAdmin):
    form = ProductosacademicosForm
    list_display = (
        'nombrerecurso',
        'clasificador',
        'perfil',
        'activarparaqueseveaenfront',
    )
    list_filter = ('clasificador', 'activarparaqueseveaenfront')
    search_fields = ('nombrerecurso',)


@admin.register(Productoslaborales)
class ProductoslaboralesAdmin(admin.ModelAdmin):
    list_display = (
        'nombreproducto',
        'fechaproducto',
        'perfil',
        'activarparaqueseveaenfront',
    )
    list_filter = ('activarparaqueseveaenfront',)
    search_fields = ('nombreproducto',)
