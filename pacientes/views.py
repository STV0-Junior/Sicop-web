from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from django.db import transaction
from django.db.models import Count, Q
from django.utils.http import urlencode

from .models import Paciente, Atendimento
from .forms import (
    PacienteForm,
    AtendimentoForm,
    PacienteAtendimentoForm,
    AcompanhamentoForm,
    BuscaForm,
)


# ─────────────────────────────────────────────
#  HOME
# ─────────────────────────────────────────────

def index(request):
    total_pacientes = Paciente.objects.count()
    total_pendentes = Atendimento.objects.filter(status='pendente').count()
    return render(request, 'pacientes/index.html', {
        'total_pacientes': total_pacientes,
        'total_pendentes': total_pendentes,
    })


# ─────────────────────────────────────────────
#  PACIENTE — CREATE (com 1º atendimento)
# ─────────────────────────────────────────────

def novo_paciente(request):
    if request.method == 'POST':
        form = PacienteAtendimentoForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data

            with transaction.atomic():
                paciente = Paciente.objects.create(
                    nome=d['nome'],
                    cpf_cns=d['cpf_cns'],
                    data_nascimento=d.get('data_nascimento'),
                    sexo=d.get('sexo') or '',
                    contato=d.get('contato') or '',
                    contato_nao_informado=d.get('contato_nao_informado', False),
                )

                Atendimento.objects.create(
                    paciente=paciente,
                    tipo_procedimento=d['tipo_procedimento'],
                    procedimento=d['procedimento'],
                    acs=d.get('acs') or '',
                    contato_acs=d.get('contato_acs') or '',
                    horario=d.get('horario'),
                    data_atendimento=d.get('data_atendimento'),
                    local=d.get('local') or '',
                    data_boleto=d.get('data_boleto'),
                )

            messages.success(request, f'Paciente {paciente.nome} cadastrado com sucesso!')
            return redirect('buscar_paciente')
    else:
        form = PacienteAtendimentoForm()

    return render(request, 'pacientes/novo_paciente.html', {'form': form})


# ─────────────────────────────────────────────
#  PACIENTE — READ (busca / lista)
# ─────────────────────────────────────────────

def buscar_paciente(request):
    busca = request.GET.get('q', '').strip()

    if busca:
        resultado = (
            Paciente.objects
            .filter(Q(cpf_cns__icontains=busca) | Q(nome__icontains=busca))
            .prefetch_related('atendimentos')
        )
    else:
        resultado = Paciente.objects.all().prefetch_related('atendimentos')

    return render(request, 'pacientes/buscar_paciente.html', {
        'resultado': resultado,
        'busca': busca,
    })


# ─────────────────────────────────────────────
#  PACIENTE — READ (detalhe)
# ─────────────────────────────────────────────

def detalhe_paciente(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    return render(request, 'pacientes/detalhe_paciente.html', {
        'paciente': paciente,
    })


# ─────────────────────────────────────────────
#  PACIENTE — UPDATE
# ─────────────────────────────────────────────

def editar_paciente(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)

    if request.method == 'POST':
        form = PacienteForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Paciente atualizado com sucesso!')
            return redirect('detalhe_paciente', pk=paciente.pk)
    else:
        form = PacienteForm(instance=paciente)

    return render(request, 'pacientes/editar_paciente.html', {
        'form': form,
        'paciente': paciente,
    })


# ─────────────────────────────────────────────
#  PACIENTE — DELETE
# ─────────────────────────────────────────────

def excluir_paciente(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)

    if request.method == 'POST':
        nome = paciente.nome
        paciente.delete()
        messages.success(request, f'Paciente {nome} excluído.')
        return redirect('buscar_paciente')

    return render(request, 'pacientes/confirmar_exclusao.html', {
        'objeto': paciente,
        'tipo': 'paciente',
        'voltar_url': reverse('detalhe_paciente', args=[paciente.pk]),
    })


# ─────────────────────────────────────────────
#  ATENDIMENTO — CREATE
# ─────────────────────────────────────────────

def novo_atendimento(request, paciente_pk):
    paciente = get_object_or_404(Paciente, pk=paciente_pk)

    if request.method == 'POST':
        form = AtendimentoForm(request.POST)
        if form.is_valid():
            atendimento = form.save(commit=False)
            atendimento.paciente = paciente
            atendimento.save()
            messages.success(request, 'Atendimento adicionado!')
            return redirect('detalhe_paciente', pk=paciente.pk)
    else:
        form = AtendimentoForm()

    return render(request, 'pacientes/editar_atendimento.html', {
        'form': form,
        'paciente': paciente,
        'novo': True,
    })


# ─────────────────────────────────────────────
#  ATENDIMENTO — UPDATE
# ─────────────────────────────────────────────

def editar_atendimento(request, pk):
    atendimento = get_object_or_404(Atendimento, pk=pk)

    if request.method == 'POST':
        form = AtendimentoForm(request.POST, instance=atendimento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Atendimento atualizado!')
            return redirect('detalhe_paciente', pk=atendimento.paciente.pk)
    else:
        form = AtendimentoForm(instance=atendimento)

    return render(request, 'pacientes/editar_atendimento.html', {
        'form': form,
        'paciente': atendimento.paciente,
        'atendimento': atendimento,
        'novo': False,
    })


# ─────────────────────────────────────────────
#  ATENDIMENTO — DELETE
# ─────────────────────────────────────────────

def excluir_atendimento(request, pk):
    atendimento = get_object_or_404(Atendimento, pk=pk)
    paciente = atendimento.paciente

    if request.method == 'POST':
        atendimento.delete()
        messages.success(request, 'Atendimento excluído.')
        return redirect('detalhe_paciente', pk=paciente.pk)

    return render(request, 'pacientes/confirmar_exclusao.html', {
        'objeto': atendimento,
        'tipo': 'atendimento',
        'voltar_url': reverse('detalhe_paciente', args=[paciente.pk]),
    })


# ─────────────────────────────────────────────
#  ACOMPANHAMENTO (lista + ficha)
# ─────────────────────────────────────────────

def acompanhamento(request):
    paciente = None
    atendimento = None
    busca = request.GET.get('q', '').strip()
    filtro_status = request.GET.get('status', '').strip()

    # Lista geral — filtra por status (ou mostra pendentes por padrão)
    qs = (
        Atendimento.objects
        .select_related('paciente')
        .order_by('data_boleto')
    )

    if filtro_status in dict(Atendimento.STATUS_CHOICES):
        lista_pendentes = qs.filter(status=filtro_status)
    else:
        lista_pendentes = qs.filter(status='pendente')

    # Se buscou, tenta abrir a ficha
    if busca:
        try:
            paciente = Paciente.objects.get(
                Q(cpf_cns__iexact=busca) | Q(cpf_cns__icontains=busca)
            )
            atendimento = (
                paciente.atendimentos.filter(status='pendente').first()
                or paciente.atendimentos.first()
            )
        except Paciente.DoesNotExist:
            messages.error(request, f'Nenhum paciente encontrado para "{busca}".')
        except Paciente.MultipleObjectsReturned:
            paciente = Paciente.objects.filter(cpf_cns__icontains=busca).first()
            atendimento = paciente.atendimentos.first() if paciente else None

    # POST — atualiza o acompanhamento
    if request.method == 'POST' and atendimento:
        form = AcompanhamentoForm(request.POST, instance=atendimento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Acompanhamento atualizado!')
            return redirect(f"{reverse('acompanhamento')}?{urlencode({'q': busca})}")
    else:
        form = AcompanhamentoForm(instance=atendimento) if atendimento else None

    return render(request, 'pacientes/acompanhamento.html', {
        'paciente': paciente,
        'atendimento': atendimento,
        'form': form,
        'busca': busca,
        'filtro_status': filtro_status,
        'lista_pendentes': lista_pendentes,
    })