from django import forms
from .models import Paciente, Atendimento


# ─────────────────────────────────────────────
#  BUSCA
# ─────────────────────────────────────────────

class BuscaForm(forms.Form):
    q = forms.CharField(
        label='CPF, CNS ou nome',
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Digite CPF, CNS ou nome...',
            'autofocus': True,
        }),
    )


# ─────────────────────────────────────────────
#  PACIENTE (Create / Update)
# ─────────────────────────────────────────────

class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = [
            'nome', 'cpf_cns', 'data_nascimento', 'sexo',
            'contato', 'contato_nao_informado',
        ]
        widgets = {
            'nome': forms.TextInput(attrs={'placeholder': 'Nome completo'}),
            'cpf_cns': forms.TextInput(attrs={'placeholder': '000.000.000-00 ou CNS'}),
            'data_nascimento': forms.DateInput(attrs={'type': 'date'}),
            'contato': forms.TextInput(attrs={'placeholder': '(00) 00000-0000'}),
        }

    def clean(self):
        """Se 'Não informado' estiver marcado, limpa o contato."""
        cleaned = super().clean()
        if cleaned.get('contato_nao_informado'):
            cleaned['contato'] = ''
        return cleaned


# ─────────────────────────────────────────────
#  ATENDIMENTO (Create / Update)
# ─────────────────────────────────────────────

class AtendimentoForm(forms.ModelForm):
    class Meta:
        model = Atendimento
        fields = [
            'tipo_procedimento', 'procedimento',
            'acs', 'contato_acs',
            'horario', 'data_atendimento', 'local',
            'data_boleto', 'status',
        ]
        widgets = {
            'tipo_procedimento': forms.RadioSelect,
            'horario': forms.TimeInput(attrs={'type': 'time'}),
            'data_atendimento': forms.DateInput(attrs={'type': 'date'}),
            'data_boleto': forms.DateInput(attrs={'type': 'date'}),
            'status': forms.RadioSelect,
            'procedimento': forms.TextInput(attrs={'placeholder': 'Ex.: Colonoscopia'}),
            'local': forms.TextInput(attrs={'placeholder': 'Ex.: Hospital Regional'}),
        }


# ─────────────────────────────────────────────
#  CADASTRO COMBINADO (paciente + 1º atendimento)
#  Usado na tela "Novo Paciente"
# ─────────────────────────────────────────────

class PacienteAtendimentoForm(forms.Form):
    """Form único para criar Paciente + primeiro Atendimento de uma vez."""

    # ── Dados do paciente ──
    nome = forms.CharField(
        max_length=200, label='Nome do paciente',
        widget=forms.TextInput(attrs={'placeholder': 'Nome completo'}),
    )
    cpf_cns = forms.CharField(
        max_length=20, label='CPF / CNS',
        widget=forms.TextInput(attrs={'placeholder': '000.000.000-00 ou CNS'}),
    )
    data_nascimento = forms.DateField(
        label='Data de nascimento', required=False,
        widget=forms.DateInput(attrs={'type': 'date'}),
    )
    sexo = forms.ChoiceField(
        label='Sexo', required=False,
        choices=[('', '—')] + list(Paciente.SEXO_CHOICES),
    )
    contato = forms.CharField(
        label='Contato', required=False, max_length=20,
        widget=forms.TextInput(attrs={'placeholder': '(00) 00000-0000'}),
    )
    contato_nao_informado = forms.BooleanField(
        label='Não informado', required=False,
    )

    # ── Dados do atendimento ──
    tipo_procedimento = forms.ChoiceField(
        choices=Atendimento.TIPO_CHOICES,
        label='Tipo de procedimento',
        widget=forms.RadioSelect,
    )
    procedimento = forms.CharField(
        max_length=200, label='Procedimento',
        widget=forms.TextInput(attrs={'placeholder': 'Ex.: Colonoscopia'}),
    )
    acs = forms.CharField(
        max_length=100, label='ACS', required=False,
    )
    contato_acs = forms.CharField(
        max_length=20, label='Contato ACS', required=False,
    )
    horario = forms.TimeField(
        label='Horário', required=False,
        widget=forms.TimeInput(attrs={'type': 'time'}),
    )
    data_atendimento = forms.DateField(
        label='Data do atendimento', required=False,
        widget=forms.DateInput(attrs={'type': 'date'}),
    )
    local = forms.CharField(
        max_length=200, label='Local', required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Ex.: Hospital Regional'}),
    )
    data_boleto = forms.DateField(
        label='Data do boleto', required=False,
        widget=forms.DateInput(attrs={'type': 'date'}),
    )

    def clean_cpf_cns(self):
        cpf = self.cleaned_data['cpf_cns']
        if Paciente.objects.filter(cpf_cns=cpf).exists():
            raise forms.ValidationError('Já existe um paciente cadastrado com esse CPF/CNS.')
        return cpf

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('contato_nao_informado'):
            cleaned['contato'] = ''
        return cleaned


# ─────────────────────────────────────────────
#  ACOMPANHAMENTO (atualização rápida)
# ─────────────────────────────────────────────

class AcompanhamentoForm(forms.ModelForm):
    class Meta:
        model = Atendimento
        fields = ['status', 'observacao', 'data_1_aviso', 'data_2_aviso']
        widgets = {
            'status': forms.RadioSelect,
            'observacao': forms.Textarea(attrs={'rows': 3}),
            'data_1_aviso': forms.DateInput(attrs={'type': 'date'}),
            'data_2_aviso': forms.DateInput(attrs={'type': 'date'}),
        }