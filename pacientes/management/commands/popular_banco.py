from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import date, timedelta
from pacientes.models import Paciente, Atendimento


PACIENTES = [
    # (nome, cpf_cns, nascimento, contato)
    ('Maria das Graças Ferreira',  '123.456.789-00', date(1968, 3, 14), '(85) 98821-1234'),
    ('João Batista Sousa',         '234.567.890-11', date(1975, 7, 22), '(85) 99134-5678'),
    ('Francisca Lima Oliveira',    '345.678.901-22', date(1990, 11, 5), '(85) 98745-9012'),
    ('Antônio Carlos Nascimento',  '456.789.012-33', date(1955, 1, 30), '(85) 99256-3456'),
    ('Ana Paula Rodrigues',        '567.890.123-44', date(2001, 6, 18), '(85) 98367-7890'),
    ('Raimundo Nonato Silva',      '678.901.234-55', date(1948, 9, 3),  None),
    ('Tereza Cristina Almeida',    '789.012.345-66', date(1983, 4, 27), '(85) 99478-2345'),
    ('José Airton Bezerra',        '890.123.456-77', date(1970, 12, 9), '(85) 98589-6789'),
]

# (paciente_idx, tipo, procedimento, acs, local, dias_a_partir_de_hoje, status)
ATENDIMENTOS = [
    # Vermelho — faltam ≤7 dias
    (0, 'exame',    'Colonoscopia',          'ACS Joana',   'Hospital Regional',    5,   'pendente'),
    (1, 'consulta', 'Cardiologia',           'ACS Pedro',   'UPA Messejana',        3,   'pendente'),

    # Amarelo — faltam 8-15 dias
    (2, 'exame',    'Ultrassom abdominal',   'ACS Lúcia',   'Clínica São Lucas',   10,   'pendente'),
    (3, 'cirurgia', 'Hérnia inguinal',       'ACS Marcos',  'Hospital Geral',      12,   'pendente'),

    # Verde — faltam >15 dias
    (4, 'consulta', 'Oftalmologia',          'ACS Carla',   'Centro de Saúde',     20,   'pendente'),
    (5, 'exame',    'Hemograma completo',    'ACS Paulo',   'Laboratório Central', 30,   'pendente'),

    # Vencidos — data já passou
    (6, 'consulta', 'Endocrinologia',        'ACS Lúcia',   'AME Aldeota',         -5,   'sem_retorno'),
    (7, 'exame',    'Eletrocardiograma',     'ACS Joana',   'UPA Parangaba',      -10,   'desistencia'),

    # Confirmado (já resolvido)
    (0, 'retorno',  'Retorno Cardiologia',   'ACS Pedro',   'Hospital Regional',   15,   'confirmado'),
]


class Command(BaseCommand):
    help = 'Popula o banco com dados fictícios para teste'

    def handle(self, *args, **kwargs):
        Atendimento.objects.all().delete()
        Paciente.objects.all().delete()
        self.stdout.write('Banco limpo.')

        pacientes_criados = []
        for nome, cpf, nasc, contato in PACIENTES:
            p = Paciente.objects.create(
                nome=nome,
                cpf_cns=cpf,
                data_nascimento=nasc,
                contato=contato or '',
                contato_nao_informado=(contato is None),
            )
            pacientes_criados.append(p)
            self.stdout.write(f'  Paciente: {nome}')

        hoje = date.today()
        for p_idx, tipo, proc, acs, local, dias, status in ATENDIMENTOS:
            paciente = pacientes_criados[p_idx]
            data_boleto = hoje + timedelta(days=dias)
            Atendimento.objects.create(
                paciente=paciente,
                tipo_procedimento=tipo,
                procedimento=proc,
                acs=acs,
                contato_acs='(85) 99000-0000',
                horario=None,
                data_atendimento=data_boleto,
                local=local,
                data_boleto=data_boleto,
                status=status,
            )
            self.stdout.write(f'    → {proc} ({status}, {dias:+d} dias)')

        self.stdout.write(self.style.SUCCESS(
            f'\nPronto! {len(pacientes_criados)} pacientes e {len(ATENDIMENTOS)} atendimentos criados.'
        ))
