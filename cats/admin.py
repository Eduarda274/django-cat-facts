from django.contrib import admin

from django.contrib import admin
from .models import CatFact


@admin.register(CatFact)
class CatFactAdmin(admin.ModelAdmin):
    # Lista no admin (colunas)
    list_display = ("id", "source", "length", "created_at")
    # Ajuda a achar rápido
    search_fields = ("fact", "source")
    # Filtro lateral
    list_filter = ("source", "created_at")
    # Só leitura: criado automaticamente
    readonly_fields = ("created_at",)

