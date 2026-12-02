# Manual Técnico — BE-Desk

Documentação técnica de arquitetura, configuração, operação e manutenção do **BE-Desk**, sistema web de reserva de espaços e organização de eventos do Bloco E do **IFRN Campus São Paulo do Potengi**.

---

## 1. Visão Geral e Stack Tecnológica

O BE-Desk é uma aplicação monolítica modular desenvolvida em **Python** com **Django**, estruturada em apps separados por domínio de negócio.

| Camada | Tecnologia / Versão | Responsabilidade |
| :--- | :--- | :--- |
| **Backend** | Python 3.11+ · Django 5.2.7 | Regras de negócio, ORM, views, autenticação e painel administrativo |
| **API interna** | Django REST Framework 3.17.1 | Endpoints de perfil e notificações em JSON |
| **Frontend** | HTML5 · CSS3 · Bootstrap 5.3 · JavaScript | Interface responsiva com suporte a modo claro/escuro |
| **Banco de dados** | SQLite (dev) · PostgreSQL 15 (produção) | Persistência relacional alternada automaticamente via `.env` |
| **Arquivos estáticos** | WhiteNoise 6.7.0 · Nginx | Servir estáticos comprimidos e mídia em produção |
| **Servidor WSGI** | Gunicorn 26.0.0 | Execução multi-worker em container |
| **Autenticação** | OAuth2 institucional (SUAP IFRN) | Login único com sincronização de matrícula e vínculo |
| **Containerização** | Docker · Docker Compose · Nginx | Orquestração de `web`, `db` e `nginx` |

---

## 2. Arquitetura de Apps

Os modelos de núcleo ficam em `bedesk`, enquanto regras específicas, rotas e telas ficam isoladas por app:

```text
BE-Desk/
├── config/            # settings.py, urls.py raiz, wsgi.py e asgi.py
├── bedesk/            # Modelos centrais (Sala, Agendamento, Profile) e lock de concorrência
├── core/              # Página inicial, fila de aprovações e dashboard administrativo
├── usuarios/          # Login, perfil, sincronização SUAP, CRUD de salas e permissões
├── reservas/          # Listagem de locais, grade semanal, pedido/cancelamento e horários fixos
├── eventos/           # Cadastro de eventos, bloqueio automático na grade e inscrições
├── avaliacoes/        # Avaliações pós-uso, médias, ranking e comando de lembrete diário
├── notificacoes/      # Notificações internas (sino no topo, API JSON e listagem)
├── relatorios/        # Exportação de médias e comentários das avaliações em CSV
├── blog/              # Publicações e comunicados do Bloco E
├── integracao_suap/   # Fluxo OAuth2 e consulta de dados na API do SUAP
├── templates/         # Templates HTML organizados por app
├── static/            # Folhas CSS por tela, JS e imagens institucionais
├── nginx/             # Configuração de proxy reverso e arquivos estáticos/mídia
└── docs/              # Documentação técnica, manual do usuário e roteiro de usabilidade
```

---

## 3. Modelo de Dados

```mermaid
erDiagram
    User ||--|| Profile : possui
    User ||--o{ Agendamento : solicita
    Sala ||--o{ Agendamento : recebe
    Sala ||--o{ HorarioFixo : possui
    Sala ||--o{ Evento : sedia
    Evento }o--o{ Agendamento : reserva_grade
    Evento ||--o{ InscricaoEvento : tem
    User ||--o{ InscricaoEvento : participa
    Agendamento ||--o| Avaliacao : recebe
    User ||--o{ Notificacao : recebe
    User ||--o{ Post : escreve
```

### Principais entidades

| App | Modelo | Campos-chave e restrições |
| :--- | :--- | :--- |
| `bedesk` | `Sala` | `nome`, `capacidade`, `foto` |
| `bedesk` | `Agendamento` | `nome`, `sala`, `motivo`, `horario`, `data_inicio`, `data_fim`, `status` (`PENDENTE`, `APROVADO`, `REJEITADO`), `usuario` |
| `bedesk` | `Profile` | `user` (1:1), `matricula`; deriva `papel` de `is_superuser` e `is_staff` |
| `reservas` | `HorarioFixo` | `sala`, `dia_semana` (seg–sex), `horario_inicio`, `horario_fim`, `descricao`; restrição única `(sala, dia_semana, horario_inicio)` |
| `eventos` | `Evento` | `nome`, `descricao`, `categoria`, `responsavel`, `sala`, `data_inicio`, `data_fim`, `horario_inicio`, `horario_fim`, `status`, `agendamentos` (M2M) |
| `eventos` | `InscricaoEvento` | `evento`, `usuario`; restrição única `(evento, usuario)` |
| `avaliacoes` | `Avaliacao` | `reserva` (1:1 com `Agendamento`), `nota`, `limpeza`, `estrutura`, `organizacao`, `conservacao` (1 a 5), `comentario` |
| `notificacoes` | `Notificacao` | `destinatario`, `titulo`, `mensagem`, `tipo`, `link`, `lida`, `criada_em` |
| `blog` | `Post` | `author`, `title`, `slug` (único), `summary`, `content`, `cover`, `is_published`, `published_at` |

---

## 4. Papéis e Permissões

Os papéis são derivados diretamente das flags nativas do `django.contrib.auth.models.User` para manter uma única fonte de verdade:

| Papel no BE-Desk | Flags Django | Permissões |
| :--- | :--- | :--- |
| **Aluno** | `is_staff=False`, `is_superuser=False` | Consultar locais/grade, solicitar e cancelar próprias reservas, inscrever-se em eventos, avaliar espaços usados, ler o blog e ver notificações |
| **Aluno bolsista** | `is_staff=True`, `is_superuser=False` | Todas as do Aluno + aprovar/rejeitar reservas, cadastrar salas, horários fixos, eventos, publicações do blog, ver indicadores e exportar CSV |
| **Professor** | `is_staff=True`, `is_superuser=True` | Todas as do Bolsista + gerenciar papéis e permissões de outros usuários em `/painel-admin/permissoes/` |

---

## 5. Regras de Negócio Críticas

1. **Grade semanal fixa (segunda a sexta, 07:00 às 18:00):** dividida em 12 faixas de 45 minutos (6 pela manhã e 6 à tarde), respeitando os intervalos entre aulas definidos em `reservas/views/salas.py` (`HORARIOS_ESTRUTURA`).
2. **Concorrência e aprovação de reservas:**
   - Pedidos `PENDENTE` não bloqueiam a grade — mais de um usuário pode solicitar a mesma faixa.
   - Ao aprovar um pedido, o sistema aplica trava transacional (`bedesk/concorrencia.py`), valida ausência de conflito com reservas aprovadas e horários fixos, e **rejeita automaticamente** os pedidos concorrentes, notificando todos os envolvidos.
3. **Horários fixos:** ocupam a grade semanal de forma recorrente sem criar registros em `Agendamento`. Bloqueiam automaticamente novas reservas e criação de eventos na mesma janela.
4. **Eventos:** ao criar ou editar um evento, `eventos/services.py` verifica conflitos e gera agendamentos `APROVADO` para todas as faixas sobrepostas; ao cancelar o evento, os horários são liberados e os inscritos recebem notificação.
5. **Avaliações pós-uso:**
   - Somente quem realizou uma reserva `APROVADO` cuja data/horário já passou pode avaliá-la, uma única vez (`OneToOneField`).
   - Avaliações com nota baixa geram alerta imediato (`AVALIACAO_BAIXA`) para a equipe administrativa.
   - O ranking de melhor/pior espaço exige um número mínimo de avaliações para evitar distorção estatística.

---

## 6. Mapa de Rotas Principais

### Área pública e do usuário autenticado
| Rota | Descrição | Autenticação |
| :--- | :--- | :--- |
| `/` | Página inicial institucional, passo a passo e FAQ | Pública |
| `/accounts/login/` e `/login/` | Tela de login e redirecionamento OAuth2 SUAP | Pública |
| `/auth/callback/` | Retorno do OAuth2 do SUAP | Pública |
| `/locais/` | Lista de espaços do Bloco E com nota média | Obrigatória |
| `/sala/<nome_sala>/` | Grade semanal da sala (parâmetro `?foco=YYYY-MM-DD`) | Pública (reservar exige login) |
| `/agendar/` | Formulário de solicitação de reserva | Obrigatória |
| `/reservas/` | Minhas Reservas (próximas, cancelamento e histórico) | Obrigatória |
| `/eventos/` e `/eventos/<pk>/` | Listagem, busca e detalhe de eventos | Pública (inscrição exige login) |
| `/avaliacoes/` e `/avaliacoes/nova/<id>/` | Pendências de avaliação e envio de nota | Obrigatória |
| `/notificacoes/` e `/notificacoes/api/` | Histórico e API JSON do sino de notificações | Obrigatória |
| `/blog/` e `/blog/<slug>/` | Comunicados e publicações do Bloco E | Pública |
| `/perfil/` | Dados do usuário sincronizados do SUAP | Obrigatória |

### Área administrativa (`is_staff` / `is_superuser`)
| Rota | Descrição |
| :--- | :--- |
| `/gerenciar/` e `/gerenciar/aprovacoes/` | Dashboard operacional e fila de aprovação/rejeição |
| `/painel-admin/` | Painel central (salas, blog e atalhos administrativos) |
| `/painel-admin/salas/criar/` | Cadastro de novos espaços |
| `/painel-admin/permissoes/` | Gestão de papéis (exclusivo para `is_superuser`) |
| `/horarios-fixos/` | Cadastro e manutenção de horários recorrentes |
| `/eventos/novo/` e `/eventos/<pk>/participantes/` | Gestão de eventos e lista de inscritos |
| `/painel-admin/avaliacoes/` | Indicadores, ranking e comentários |
| `/painel-admin/avaliacoes/medias.csv` | Exportação CSV das médias por espaço |
| `/painel-admin/avaliacoes/comentarios.csv` | Exportação CSV dos comentários |
| `/blog/admin/` | Criação, edição e publicação de postagens |

---

## 7. Variáveis de Ambiente

Copie `.env.example` para `.env` na raiz do projeto:

| Variável | Obrigatória em dev? | Obrigatória em prod? | Descrição |
| :--- | :---: | :---: | :--- |
| `SUAP_OAUTH_CLIENT_ID` | Apenas para login SUAP | Sim | Client ID da aplicação cadastrada no SUAP |
| `SUAP_OAUTH_CLIENT_SECRET` | Apenas para login SUAP | Sim | Client Secret da aplicação no SUAP |
| `SUAP_OAUTH_REDIRECT_URI` | Apenas para login SUAP | Sim | URL exata de retorno (ex.: `http://localhost:8000/auth/callback/`) |
| `SUAP_API_URL` | Não (padrão oficial) | Não | Base da API SUAP (`https://suap.ifrn.edu.br`) |
| `DEBUG` | Não (`True` padrão) | Sim (`False`) | Modo de depuração do Django |
| `SECRET_KEY` | Não | Sim | Chave criptográfica do Django |
| `ALLOWED_HOSTS` | Não (`*` padrão) | Sim | Domínios permitidos separados por vírgula |
| `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `DB_HOST`, `DB_PORT` | Não (usa SQLite) | Sim (Docker) | Credenciais do banco PostgreSQL |

---

## 8. Instalação Limpa (Desenvolvimento Local)

### Pré-requisitos
- Python **3.11** ou **3.12**
- Git

### Passo a passo
```bash
# 1. Clonar o repositório
git clone https://github.com/WallisonAndre/BE-Desk.git
cd BE-Desk

# 2. Criar e ativar o ambiente virtual
python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Linux / macOS:
source venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Configurar variáveis de ambiente (opcional se não usar login SUAP localmente)
cp .env.example .env

# 5. Aplicar migrações no banco SQLite
python manage.py migrate

# 6. (Opcional) Criar superusuário local para acesso ao /admin/ e testes
python manage.py createsuperuser

# 7. Validar integridade e executar a suíte de testes
python manage.py check
python manage.py test

# 8. Iniciar o servidor local
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/` no navegador.

---

## 9. Deploy em Produção (Docker Compose)

A pilha de produção sobe três containers coordenados (`db` com PostgreSQL 15, `web` com Gunicorn e `nginx` na porta 80):

```bash
# 1. Crie e preencha o .env com DEBUG=False, SECRET_KEY, ALLOWED_HOSTS,
#    credenciais POSTGRES_* e credenciais SUAP de produção
cp .env.example .env

# 2. Construa e suba os serviços
docker compose up -d --build
```

Ao iniciar, o script `entrypoint.sh` executa automaticamente:
1. Espera ativa até o PostgreSQL responder na porta `5432`;
2. `python manage.py migrate --noinput`;
3. `python manage.py collectstatic --noinput`;
4. `gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3`.

---

## 10. Manutenção e Rotinas Agendadas

### Lembrete diário de avaliação
Comando idempotente para notificar usuários que utilizaram um espaço e ainda não o avaliaram (recomendado agendar via `cron` uma vez ao dia):

```bash
# Simulação sem gravar notificações
python manage.py lembrar_de_avaliar --simular

# Execução real
python manage.py lembrar_de_avaliar
```

### Verificação de migrações e testes
```bash
python manage.py makemigrations --check --dry-run
python manage.py test --verbosity=2
```
