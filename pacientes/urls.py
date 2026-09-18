from django.urls import path
from . import views

urlpatterns = [
    # ── Home ──
    path('', views.index, name='index'),

    # ── Paciente — CRUD ──
    path('novo-paciente/', views.novo_paciente, name='novo_paciente'),
    path('buscar/', views.buscar_paciente, name='buscar_paciente'),
    path('paciente/<int:pk>/', views.detalhe_paciente, name='detalhe_paciente'),
    path('paciente/<int:pk>/editar/', views.editar_paciente, name='editar_paciente'),
    path('paciente/<int:pk>/excluir/', views.excluir_paciente, name='excluir_paciente'),

    # ── Atendimento — CRUD ──
    path('paciente/<int:paciente_pk>/atendimento/novo/',
         views.novo_atendimento, name='novo_atendimento'),
    path('atendimento/<int:pk>/editar/',
         views.editar_atendimento, name='editar_atendimento'),
    path('atendimento/<int:pk>/excluir/',
         views.excluir_atendimento, name='excluir_atendimento'),

    # ── Acompanhamento ──
    path('acompanhamento/', views.acompanhamento, name='acompanhamento'),
]