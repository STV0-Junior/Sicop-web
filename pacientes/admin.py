from django.contrib import admin
from .models import Paciente, Atendimento


class AtendimentoInline(admin.TabularInline):
    model = Atendimento
    extra = 0
    fields = ['tipo_procedimento', 'procedimento', 'data_boleto', 'status', 'nivel_alerta']
    readonly_fields = ['nivel_alerta']

    def nivel_alerta(self, obj):
        return obj.nivel_alerta()


@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cpf_cns', 'contato', 'criado_em']
    search_fields = ['nome', 'cpf_cns']
    inlines = [AtendimentoInline]


@admin.register(Atendimento)
class AtendimentoAdmin(admin.ModelAdmin):
    list_display = ['paciente', 'tipo_procedimento', 'procedimento', 'data_boleto', 'status', 'nivel_alerta_display', 'dias_faltantes_display']
    list_filter = ['status', 'tipo_procedimento']
    search_fields = ['paciente__nome', 'paciente__cpf_cns']

    def nivel_alerta_display(self, obj):
        return obj.nivel_alerta()
    nivel_alerta_display.short_description = 'Alerta'

    def dias_faltantes_display(self, obj):
        return obj.label_alerta()
    dias_faltantes_display.short_description = 'Dias faltantes'
