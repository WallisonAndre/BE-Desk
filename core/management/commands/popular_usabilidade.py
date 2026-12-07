"""Popula dados fictícios idempotentes para os testes de usabilidade e aceitação.

Uso:
    python manage.py popular_usabilidade
    python manage.py popular_usabilidade --usuario 20231011110001
"""

from datetime import date, datetime, time, timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from bedesk.models import Agendamento, Sala
from eventos.models import Evento
from eventos.services import reservar_espaco
from reservas.models import HorarioFixo

User = get_user_model()


def _proximo_dia_util(a_partir_de, dias_minimos=7):
    alvo = a_partir_de + timedelta(days=dias_minimos)
    while alvo.weekday() >= 5:
        alvo += timedelta(days=1)
    return alvo


def _dia_util_passado(a_partir_de, dias_atras=4):
    alvo = a_partir_de - timedelta(days=dias_atras)
    while alvo.weekday() >= 5:
        alvo -= timedelta(days=1)
    return alvo


class Command(BaseCommand):
    help = 'Cria espaços, evento, horário fixo e reserva concluída para testes de usabilidade.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--usuario',
            type=str,
            default='',
            help='Username (matrícula) de um usuário existente para receber a reserva concluída da T5.',
        )

    def handle(self, *args, **opcoes):
        ginasio, _ = Sala.objects.get_or_create(nome='Ginásio', defaults={'capacidade': 80})
        sala_jogos, _ = Sala.objects.get_or_create(nome='Sala de Jogos', defaults={'capacidade': 20})

        coordenacao, criada = User.objects.get_or_create(
            username='coordenacao_teste',
            defaults={
                'first_name': 'Coordenação',
                'last_name': 'Bloco E',
                'is_staff': True,
                'is_superuser': True,
            },
        )
        if criada:
            coordenacao.set_unusable_password()
            coordenacao.save()

        HorarioFixo.objects.get_or_create(
            sala=ginasio,
            dia_semana=HorarioFixo.SEGUNDA,
            horario_inicio=time(8, 50),
            defaults={
                'horario_fim': time(10, 20),
                'descricao': 'Treino de futsal da equipe do campus',
                'criado_por': coordenacao,
            },
        )

        hoje = date.today()
        data_evento = _proximo_dia_util(hoje, dias_minimos=7)
        evento, ev_criado = Evento.objects.get_or_create(
            nome='Torneio de Futsal',
            status=Evento.PROGRAMADO,
            defaults={
                'descricao': 'Torneio estudantil aberto a todas as turmas do campus no Bloco E.',
                'categoria': 'ESPORTIVO',
                'responsavel': coordenacao,
                'sala': ginasio,
                'data_inicio': data_evento,
                'data_fim': data_evento,
                'horario_inicio': time(14, 50),
                'horario_fim': time(16, 20),
                'criado_por': coordenacao,
            },
        )
        if ev_criado:
            reservar_espaco(evento)

        alvos = []
        username_informado = opcoes['usuario'].strip()
        if username_informado:
            usuario = User.objects.filter(username=username_informado).first()
            if usuario is None:
                self.stderr.write(self.style.ERROR(f'Usuário "{username_informado}" não encontrado.'))
                return
            alvos.append(usuario)
        else:
            for indice in (1, 2, 3):
                u, novo = User.objects.get_or_create(
                    username=f'participante_p{indice}',
                    defaults={'first_name': f'Participante P{indice}'},
                )
                if novo:
                    u.set_unusable_password()
                    u.save()
                alvos.append(u)

        data_passada = _dia_util_passado(hoje, dias_atras=4)
        hora_uso = time(13, 0)
        inicio_aware = timezone.make_aware(datetime.combine(data_passada, hora_uso))
        fim_aware = timezone.make_aware(datetime.combine(data_passada, time(13, 45)))

        criadas_t5 = 0
        for usuario in alvos:
            existe_pendente = Agendamento.objects.filter(
                usuario=usuario,
                sala=sala_jogos,
                status='APROVADO',
                avaliacao__isnull=True,
                data_inicio__lt=timezone.now(),
            ).exists()
            if not existe_pendente:
                Agendamento.objects.create(
                    nome='Atividade de integração na Sala de Jogos',
                    sala=sala_jogos,
                    motivo='Uso recreativo no intervalo entre aulas.',
                    horario=hora_uso,
                    data_inicio=inicio_aware,
                    data_fim=fim_aware,
                    status='APROVADO',
                    usuario=usuario,
                )
                criadas_t5 += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Dados de usabilidade prontos: salas (Ginásio, Sala de Jogos), '
                f'horário fixo, evento "{evento.nome}" ({evento.data_inicio:%d/%m/%Y}) '
                f'e {criadas_t5} reserva(s) concluída(s) criada(s) para avaliação.'
            )
        )
