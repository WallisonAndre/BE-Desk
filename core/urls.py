from django.urls import path

from core.views.dashboard import aprovacoes, gerenciar_reservas, mudar_status_reserva
from core.views.public import inicio, manual_usuario, reserva_sucesso

urlpatterns = [
    path("", inicio, name="inicio"),
    path("manual/", manual_usuario, name="manual_usuario"),
    path("sucesso/", reserva_sucesso, name="reserva_sucesso"),
    path("gerenciar/", gerenciar_reservas, name="listar_pendentes"),
    path("gerenciar/aprovacoes/", aprovacoes, name="aprovacoes"),
    path(
        "gerenciar/aprovar/<int:agendamento_id>/",
        mudar_status_reserva,
        {"novo_status": "APROVADO"},
        name="aprovar_reserva",
    ),
    path(
        "gerenciar/rejeitar/<int:agendamento_id>/",
        mudar_status_reserva,
        {"novo_status": "REJEITADO"},
        name="rejeitar_reserva",
    ),
]
