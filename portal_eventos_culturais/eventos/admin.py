from django.contrib import admin
from .models import Evento, Sessao, Inscricao

class SessaoInline(admin.TabularInline):
    model = Sessao
    extra = 0

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "categoria", "status", "criado_em")
    list_filter = ("status", "categoria")
    search_fields = ("titulo", "descricao")
    inlines = [SessaoInline]

@admin.register(Sessao)
class SessaoAdmin(admin.ModelAdmin):
    list_display = ("evento", "data", "horario", "local", "vagas", "status")
    list_filter = ("status", "data")
    search_fields = ("evento__titulo", "local")

@admin.register(Inscricao)
class InscricaoAdmin(admin.ModelAdmin):
    list_display = ("participante", "sessao", "data_inscricao", "status")
    list_filter = ("status", "data_inscricao")
    search_fields = ("participante__username", "sessao__evento__titulo")
