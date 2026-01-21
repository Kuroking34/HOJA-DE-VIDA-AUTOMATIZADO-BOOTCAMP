from django.contrib import admin
# Añadimos Certificado a la lista de importación
from .models import (
    DatosPersonales, 
    ExperienciaLaboral, 
    Reconocimientos, 
    CursosRealizados, 
    ProductosAcademicos, 
    VentaGarage,
    Certificado  # <--- Agregado
)

# Registros anteriores
admin.site.register(DatosPersonales)
admin.site.register(ExperienciaLaboral)
admin.site.register(Reconocimientos)
admin.site.register(CursosRealizados)
admin.site.register(ProductosAcademicos)
admin.site.register(VentaGarage)

# Registro del nuevo modelo de Certificados
@admin.register(Certificado)
class CertificadoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'fecha', 'activar_front')