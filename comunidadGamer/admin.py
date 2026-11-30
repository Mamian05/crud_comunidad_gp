from django.contrib import admin
from .models import Comunidad


@admin.register(Comunidad)
class ComunidadAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'tipo', 'fecha_creacion')
    search_fields = ('nombre', 'tipo')
