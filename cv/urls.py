from django.urls import path
from . import views

urlpatterns = [
    path('', views.cv_automatico, name='cv'),
    path('imprimir/', views.imprimir_hoja_vida, name='imprimir_hoja_vida'),
    path(
        'imprimir-certificados/',
        views.imprimir_certificados,   # 👈 AQUÍ
        name='imprimir_certificados'
    ),
]
