from pathlib import Path

from django.conf import settings
from django.http import Http404, HttpResponse
from django.shortcuts import render


def inicio(request):
    return render(request, "core/inicio.html")


def reserva_sucesso(request):
    return render(request, "core/sucesso.html")


def manual_usuario(request):
    """Serve o manual do usuário em HTML diretamente a partir de docs/index.html."""
    arquivo = Path(settings.BASE_DIR) / "docs" / "index.html"
    if not arquivo.is_file():
        raise Http404("Manual do usuário não encontrado.")
    return HttpResponse(
        arquivo.read_text(encoding="utf-8"),
        content_type="text/html; charset=utf-8",
    )
