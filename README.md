<p align="center">
  <img src="https://img.shields.io/badge/BE_Desk-Gestão_e_Reservas-007BFF?style=for-the-badge&logo=basketball" alt="BE-Desk Banner">
</p>

<h1 align="center">🏀 BE-Desk 📋</h1>

<p align="center">
  <strong>Organização e praticidade ao seu alcance.</strong><br>
  Sistema online de reserva de espaços e organização de eventos do Bloco E do IFRN.
</p>

<p align="center">
  <a href="http://3.145.173.156/"><strong>🌐 Sistema Publicado</strong></a> ·
  <a href="https://wallisonandre.github.io/BE-Desk/"><strong>📘 Manual do Usuário (GitHub Pages)</strong></a> ·
  <a href="http://3.145.173.156/manual/"><strong>📄 Manual no Servidor</strong></a> ·
  <a href="https://github.com/users/devigMurilo/projects/2"><strong>📋 Quadro Kanban</strong></a>
</p>

---

## 📖 Sobre o Projeto

O **BE-Desk** nasceu para modernizar e digitalizar o uso dos espaços do Bloco E do IFRN — quadra, ginásio e salas —, tanto nas reservas do dia a dia quanto nos eventos abertos à comunidade acadêmica.

Combinamos a necessidade de um controle interno rigoroso com a facilidade de acesso para alunos e servidores. O sistema substitui os antigos registros manuais por uma plataforma digital, com login pela conta institucional do SUAP.

### 🚀 Funcionalidades Principais
- [x] **Reserva de Espaços:** Pedido de horário na grade da sala, com aprovação pela administração. Vários pedidos podem disputar a mesma faixa; ao aprovar um, os concorrentes são recusados automaticamente e avisados.
- [x] **Grade de Horários:** Visualização por sala e por semana, mostrando o que já está ocupado — reservas aprovadas, eventos e horários fixos. Pedido pendente não ocupa a grade.
- [x] **Horários Fixos:** Aulas, treinos e atividades que se repetem toda semana, cadastrados pela administração e bloqueados na grade.
- [x] **Eventos:** Atividades esportivas, acadêmicas e institucionais com inscrição de participantes e limite de vagas. O evento reserva o espaço automaticamente e bloqueia conflitos.
- [x] **Avaliação dos Espaços:** Depois do uso, quem reservou dá nota geral e por critério (limpeza, estrutura, organização e conservação), com comentário opcional. A média aparece nas telas do espaço, notas baixas avisam a administração na hora e um lembrete é enviado a quem ainda não avaliou.
- [x] **Login Institucional:** Autenticação pelo SUAP, sem senha separada.
- [x] **Notificações:** Avisos de aprovação, recusa e mudança em reservas e eventos, além dos lembretes e alertas de avaliação.
- [x] **Blog:** Publicações e comunicados do bloco.
- [x] **Painel Administrativo:** Aprovação de pedidos, gestão de salas e permissões, indicadores de avaliação (ranking de melhor e pior espaço) e exportação das médias e comentários em CSV.

---

## 🛠 Tecnologias Utilizadas

As principais ferramentas usadas no desenvolvimento do sistema:

- [**Python / Django**](https://www.djangoproject.com/) - Core do sistema, lógica de negócio e painel administrativo.
- [**HTML5 / CSS3 / JavaScript**](https://developer.mozilla.org/pt-BR/) - Interface responsiva para dispositivos móveis e desktops.
- [**SQLite**](https://www.sqlite.org/index.html) / [**PostgreSQL**](https://www.postgresql.org/) - Banco de dados: SQLite em desenvolvimento, PostgreSQL em produção.
- [**Docker / Nginx**](https://www.docker.com/) - Containerização e servidor para deploys robustos e seguros.

---

## 👥 Equipe

| Integrante | Papel | GitHub |
| --- | --- | --- |
| Elison | Product Owner | [@ellisonpanda](https://github.com/ellisonpanda) |
| Wallison André | Scrum Master | [@WallisonAndre](https://github.com/WallisonAndre) |
| Igor Murilo | Desenvolvimento | [@devigMurilo](https://github.com/devigMurilo) |

Turma de Informática para Internet — 4V, disciplina de Projeto e Desenvolvimento de Sistemas para Internet.

---

<h2 align="center">🚀 Como Executar o Projeto</h2>

<p align="center">
  Siga os passos abaixo para configurar e iniciar o <strong>BE-Desk</strong> em ambiente de desenvolvimento.
</p>

<br>

### 📦 1. Clone o repositório

```bash
git clone https://github.com/WallisonAndre/BE-Desk.git
cd BE-Desk
```

### 🐍 2. Crie um ambiente virtual

```bash
python -m venv venv
```

### ▶️ 3. Ative o ambiente virtual

**Windows (PowerShell/CMD):**

```bash
.\venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 📥 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### ⚙️ 5. Configure as variáveis de ambiente

Copie o arquivo de exemplo e preencha com as credenciais da aplicação OAuth2 do SUAP:

```bash
cp .env.example .env
```

```text
SUAP_OAUTH_CLIENT_ID=seu_client_id
SUAP_OAUTH_CLIENT_SECRET=seu_client_secret
SUAP_OAUTH_REDIRECT_URI=http://localhost:8000/auth/callback/
SUAP_API_URL=https://suap.ifrn.edu.br
```

> ⚠️ O `SUAP_OAUTH_REDIRECT_URI` precisa ser **idêntico** ao cadastrado na aplicação no SUAP, incluindo a barra final. Qualquer diferença resulta em `Mismatching redirect URI` na hora de entrar.

O sistema sobe sem o `.env` — apenas o login pelo SUAP fica indisponível.

### 🗄️ 6. Configure o banco de dados

```bash
python manage.py migrate
```

Opcionalmente, valide a integridade do ambiente e execute a suíte de testes automatizados:

```bash
python manage.py check
python manage.py test
```

### ▶️ 7. Inicie o servidor

```bash
python manage.py runserver
```

### 🌐 8. Acesse o sistema

Abra o navegador e acesse:

```text
http://127.0.0.1:8000/
```

---

## 📚 Documentação e Entregas

A pasta [`docs/`](docs/README.md) concentra a documentação técnica, o manual do usuário, os resultados dos testes de usabilidade e as evidências dos testes de aceitação:

- **[Sistema Publicado (Produção)](http://3.145.173.156/):** instância em funcionamento do BE-Desk (também com o manual integrado em [`/manual/`](http://3.145.173.156/manual/)).
- **[Manual Técnico](docs/manual-tecnico.md):** arquitetura de apps, modelo de dados, papéis/permissões, regras de negócio, mapa de rotas, variáveis de ambiente, instalação limpa e deploy com Docker Compose.
- **[Manual do Usuário (GitHub Pages)](https://wallisonandre.github.io/BE-Desk/):** versão interativa publicada via GitHub Pages (código-fonte em [`docs/index.html`](docs/index.html)), pronta para leitura online e impressão em PDF.
- **[Manual do Usuário (Markdown)](docs/manual-usuario.md):** guia passo a passo para alunos, servidores e equipe da coordenação.
- **[Testes de Usabilidade (Roteiro e Resultados — Anexos A a E)](docs/roteiro-testes-usabilidade.md):** protocolo aplicado com participantes dos 3 níveis (iniciante, intermediário e avançado), resultados consolidados por tarefa/nível e problemas registrados nas issues [#63](https://github.com/WallisonAndre/BE-Desk/issues/63) e [#64](https://github.com/WallisonAndre/BE-Desk/issues/64) (`label: usabilidade`). Também disponível no modelo oficial preenchido em **[`.docx`](docs/roteiro-testes-usabilidade.docx)**.
- **[Testes de Aceitação (Issues #55 a #58)](docs/evidencias-aceitacao/):** 4 casos de teste executados em produção cobrindo cenários de sucesso e erro ([#55](https://github.com/WallisonAndre/BE-Desk/issues/55), [#56](https://github.com/WallisonAndre/BE-Desk/issues/56), [#57](https://github.com/WallisonAndre/BE-Desk/issues/57) e [#58](https://github.com/WallisonAndre/BE-Desk/issues/58)), com prints de evidência.



---

## 📂 Estrutura do Projeto

O BE-Desk é um projeto **Django** dividido em apps por domínio. Os modelos do núcleo ficam concentrados em `bedesk`, e os demais apps trazem as regras, as rotas e as telas de cada parte do sistema.

```text
BE-Desk/
├── config/              # settings, urls raiz, wsgi e asgi do projeto
│
├── bedesk/              # modelos do núcleo: Sala, Agendamento e Profile
├── core/                # página inicial e painel administrativo
├── usuarios/            # login, cadastro, perfil e permissões
├── reservas/            # locais, grade de horários, pedido de reserva e horários fixos
├── avaliacoes/          # avaliação dos espaços após o uso, médias e lembretes
├── eventos/             # eventos nos espaços, com inscrição de participantes
├── notificacoes/        # notificações internas (sino e listagem)
├── blog/                # publicações e administração do blog
├── integracao_suap/     # autenticação OAuth2 com o SUAP
├── relatorios/          # exportação de relatórios em CSV (médias e comentários das avaliações)
│
├── templates/           # templates HTML, uma pasta por app
├── static/              # css, js e imagens
├── media/               # arquivos enviados pelos usuários
├── docs/                # manuais, roteiro/resultados de usabilidade, evidências, diagramas e protótipos
│
├── nginx/               # configuração do servidor
├── Dockerfile           # imagem da aplicação
├── docker-compose.yml   # orquestração dos containers
├── entrypoint.sh        # script de inicialização do container
├── manage.py            # utilitário de linha de comando do Django
└── requirements.txt     # dependências Python
```

### Como os apps se organizam

O `bedesk` guarda os modelos usados por todo o sistema e não tem rotas próprias. Quem expõe as telas de sala e reserva é o `reservas`, que também tem o modelo de horário fixo, e quem expõe o painel do administrador é o `core`. Já `avaliacoes`, `eventos`, `notificacoes` e `blog` são autocontidos: têm modelo, rotas e telas próprios. O `relatorios` não tem modelo: só lê os dados dos outros apps e os entrega em CSV.

Onde a quantidade de telas justifica, as views ficam em pacote em vez de arquivo único:

```text
reservas/views/     salas.py, reservas.py, horarios_fixos.py, ajax.py
core/views/         public.py (site), dashboard.py (administração)
eventos/views/      eventos.py
relatorios/views/   avaliacoes.py — exportação das avaliações em CSV
notificacoes/services/   notificar.py — funções que disparam as notificações
eventos/services.py      ocupa e libera a grade de horários do evento
avaliacoes/services.py   quem pode avaliar, médias, ranking e lembretes
```

### Lembrete de avaliação

O lembrete para quem usou um espaço e ainda não o avaliou é enviado por um comando, feito para rodar uma vez por dia no servidor (por exemplo, via cron):

```bash
python manage.py lembrar_de_avaliar            # envia os lembretes
python manage.py lembrar_de_avaliar --simular  # mostra quem receberia, sem enviar
```

Rodar mais de uma vez no mesmo dia não duplica nada: cada reserva recebe um único lembrete.

---

## 🌿 Branches e Fluxo de Trabalho

O trabalho do dia a dia acontece em uma branch por tarefa, e tudo chega à `main` por Pull Request:

| Branch | Papel |
| --- | --- |
| `main` | Versão estável e base de toda tarefa nova. |
| `feat/…` `fix/…` `chore/…` | Uma branch por tarefa, criada a partir da `main`. |

### Prefixos

O mesmo vocabulário vale para o nome da branch e para a mensagem do commit:

- `feat:` funcionalidade nova
- `fix:` correção de comportamento
- `refactor:` reorganização interna, sem mudança de funcionalidade
- `chore:` manutenção do repositório e configuração
- `task:` tarefa técnica que não é erro nem funcionalidade

### Ciclo de uma tarefa

```bash
# 1. parta da main atualizada
git switch main
git pull

# 2. crie a branch da tarefa
git switch -c feat/nome-da-tarefa

# 3. faça os commits
git commit -m "feat: descreve o que passou a existir"

# 4. publique a branch
git push -u origin feat/nome-da-tarefa

# 5. abra o Pull Request
gh pr create --repo WallisonAndre/BE-Desk --base main
```

> ⚠️ O `--repo` é obrigatório: como este repositório é um fork, sem ele o Pull Request nasce apontando para o repositório de origem.

### Commits

O assunto vai em uma linha curta, no imperativo e com o prefixo da tabela acima. Quando a mudança não é óbvia, o corpo do commit explica **por que** ela foi feita, não o que o diff já mostra.

### Issues

As issues são abertas pelos formulários em `.github/ISSUE_TEMPLATE`:

| Formulário | Label | Quando usar |
| --- | --- | --- |
| Funcionalidade | `enhancement` | funcionalidade ou melhoria percebida pelo usuário |
| Bug | `bug` | erro ou comportamento inesperado do sistema |
| Tarefa técnica | `task` | atividade técnica que não é bug nem funcionalidade |

### Definição de Pronto

Um item só é considerado pronto quando cumpre todos estes pontos:

- [x] código na `main` por Pull Request, revisado por outro integrante;
- [x] suíte de testes passando (`python manage.py test`) e funcionalidade conferida manualmente na tela;
- [x] todos os critérios de aceitação da issue marcados;
- [x] issue fechada e cartão movido para `Done` no quadro.

### Quadro de Acompanhamento

O andamento das tarefas fica no Project **[BE-Desk](https://github.com/users/devigMurilo/projects/2)**, onde cada issue é acompanhada pelas colunas `Backlog`, `Sprint Backlog (To do)`, `In Progress`, `In Review` e `Done`.
