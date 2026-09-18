from django.db import models
from datetime import date


class Paciente(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
        ('I', 'Ignorado'),
    ]

    nome = models.CharField(max_length=200, verbose_name='Nome do paciente')
    cpf_cns = models.CharField(max_length=20, unique=True, verbose_name='CPF / CNS')
    data_nascimento = models.DateField(null=True, blank=True, verbose_name='Data de nascimento')
    sexo = models.CharField(
        max_length=1, choices=SEXO_CHOICES, blank=True, default='',
        verbose_name='Sexo',
    )
    contato = models.CharField(max_length=20, blank=True, verbose_name='Contato')
    contato_nao_informado = models.BooleanField(default=False, verbose_name='Não informado')
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Paciente'
        verbose_name_plural = 'Pacientes'
        ordering = ['nome']

    def __str__(self):
        return f'{self.nome} ({self.cpf_cns})'


class Atendimento(models.Model):
    TIPO_CHOICES = [
        ('consulta', 'Consulta'),
        ('exame', 'Exame'),
        ('cirurgia', 'Cirurgia'),
        ('retorno', 'Retorno'),
    ]

    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('confirmado', 'Confirmado'),
        ('sem_retorno', 'Sem retorno'),
        ('desistencia', 'Desistência'),
    ]

    paciente = models.ForeignKey(
        Paciente, on_delete=models.CASCADE, related_name='atendimentos',
    )
    tipo_procedimento = models.CharField(
        max_length=20, choices=TIPO_CHOICES, verbose_name='Tipo de procedimento',
    )
    procedimento = models.CharField(max_length=200, verbose_name='Procedimento')
    acs = models.CharField(max_length=100, blank=True, verbose_name='ACS')
    contato_acs = models.CharField(max_length=20, blank=True, verbose_name='Contato ACS')
    horario = models.TimeField(null=True, blank=True, verbose_name='Horário')
    data_atendimento = models.DateField(null=True, blank=True, verbose_name='Data')
    local = models.CharField(max_length=200, blank=True, verbose_name='Local')
    data_boleto = models.DateField(null=True, blank=True, verbose_name='Data do boleto')
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='pendente',
        verbose_name='Status',
    )
    observacao = models.TextField(blank=True, verbose_name='Observação')
    data_1_aviso = models.DateField(null=True, blank=True, verbose_name='Data 1º aviso')
    data_2_aviso = models.DateField(null=True, blank=True, verbose_name='Data 2º aviso')
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Atendimento'
        verbose_name_plural = 'Atendimentos'
        ordering = ['-criado_em']

    def __str__(self):
        return f'{self.paciente.nome} — {self.get_tipo_procedimento_display()} ({self.data_boleto})'

    # ─────────────────────────────────────────────
    #  Lógica de prazo — agora como @property
    #  (permite usar {{ atendimento.nivel_alerta }} direto)
    # ─────────────────────────────────────────────

    @property
    def dias_faltantes(self):
        """Quantos dias faltam até o vencimento do boleto.
        Negativo = já venceu. None = sem data."""
        if not self.data_boleto:
            return None
        return (self.data_boleto - date.today()).days

    @property
    def nivel_alerta(self):
        """Classificação usada como classe CSS no template."""
        dias = self.dias_faltantes
        if dias is None:
            return 'sem-data'
        if dias < 0:
            return 'vencido'
        if dias <= 7:
            return 'vermelho'
        if dias <= 15:
            return 'amarelo'
        return 'verde'

    @property
    def label_alerta(self):
        """Texto amigável exibido no badge."""
        dias = self.dias_faltantes
        if dias is None:
            return '—'
        if dias < 0:
            return f'Vencido há {abs(dias)} dia(s)'
        if dias == 0:
            return 'Hoje!'
        return f'{dias} dia(s)'