# Roteiro de Testes de Usabilidade — BE-Desk

**Turma:** InfoWeb 4V  
**Disciplina:** Projeto e Desenvolvimento de Sistemas para Internet — IFRN Campus São Paulo do Potengi

| Campo | Preenchimento | Campo | Preenchimento |
| :--- | :--- | :--- | :--- |
| **Sistema:** | BE-Desk (`http://3.145.173.156/`) | **Equipe:** | Elison, Wallison André e Igor Murilo |
| **Facilitador(a):** | Wallison André e Igor Murilo | **Observador(a):** | Wallison André e Igor Murilo |
| **Cronometrista:** | Wallison André e Igor Murilo | **Local e datas:** | IFRN Campus São Paulo do Potengi · 11/12/2026 |

---

## 1. Como funciona

| Etapa | O que fazer |
| :--- | :--- |
| **Antes** | Definir tarefas, recrutar participantes, preparar o sistema com dados fictícios, imprimir os anexos |
| **Durante** | Uma sessão por participante: acolhida, termo, perfil, tarefas e conversa final |
| **Depois** | Juntar as fichas, listar os problemas e abrir issues no GitHub |

---

## 2. Quem participa

De preferência, usuários-alvo: as pessoas que de fato vão usar o sistema (alunos e servidores do IFRN). Se não for possível, colegas de outras equipes ou pessoas da comunidade. **Quem desenvolveu o sistema nunca participa como usuário.**

Recrutem pelo menos **3 pessoas**, uma de cada nível (o nível é definido pelo questionário do Anexo B):

| Nível | Perfil |
| :--- | :--- |
| **1 · Iniciante** | Usa pouco o computador; raramente faz cadastros ou preenche formulários on-line |
| **2 · Intermediário** | Usa redes sociais, e-mail e alguns sistemas (como o SUAP) sem dificuldade |
| **3 · Avançado** | Usa muitos sistemas, aprende sozinho, já trabalhou ou estudou tecnologia |

---

## 3. Papéis da equipe

- **Facilitador(a):** conduz a sessão e é a única pessoa que fala com o participante.
- **Observador(a):** preenche a ficha de observação, anotando onde a pessoa hesita, erra ou comenta.
- **Cronometrista:** marca o tempo de cada tarefa (pode ser a mesma pessoa que observa).

---

## 4. Checklist antes da sessão

- [x] Sistema **BE-Desk** funcionando, com dados fictícios e conta de teste configurada
- [x] Navegador aberto na página inicial, sem senhas salvas da equipe
- [x] Anexos A, B, C e D impressos (um conjunto por participante)
- [x] Cronômetro e caneta
- [x] Manual do usuário impresso ou aberto em outra aba (`https://wallisonandre.github.io/BE-Desk/` ou `/manual/`)

> **Preparação dos dados fictícios no BE-Desk antes de cada sessão:**
> - **Acesso:** deixar a sessão autenticada com uma conta de usuário comum (ou usar a conta SUAP do próprio participante, caso seja aluno/servidor do campus).
> - **Espaços (T1, T4 e T5):** cadastrar pelo menos a **Piscina** e o **Ginásio**, garantindo horários livres pela manhã na semana em curso.
> - **Evento (T2 e T3):** cadastrar o evento futuro **"Torneio Interclasses de Futsal"** aberto a inscrições, garantindo que o participante ainda não esteja inscrito nele.
> - **Independência entre sessões:** todas as tarefas independem de aprovação administrativa e desfazem as próprias alterações ao final (inscrição cancelada na T3 e reserva cancelada na T5).

---

## 5. Roteiro

O importante é passar as mesmas instruções para todos.

### Acolhida
> *"Olá! Obrigado(a) por participar. Hoje você vai testar o BE-Desk, um sistema criado por alunos do campus para agendar espaços e acompanhar eventos do Bloco E. Quero reforçar que estamos avaliando o sistema, e não você — não existe resposta certa ou errada. Se algo ficar confuso ou difícil, o problema é do sistema, e descobrir isso é exatamente o que vai nos ajudar a melhorar."*

### Termo e perfil
1. Entregue o **Anexo A (Termo de consentimento)** para leitura e assinatura (e do responsável, caso o participante seja menor de 18 anos).
2. Entregue o **Anexo B (Questionário de perfil)** e, ao final, some os pontos no rodapé para classificar o nível (1, 2 ou 3).

### Instruções
> *"Vou entregar um cartão por vez com uma situação prática. Peço que você leia em voz alta e tente resolver usando o sistema como faria normalmente. Enquanto navega, tente pensar em voz alta — diga o que está procurando, o que espera que aconteça ao clicar em algo e se algo parecer estranho. Eu não vou poder dar dicas durante as tarefas, mas se tiver dúvida pode perguntar."*

### Durante cada tarefa
- Entregue o cartão da tarefa (**Anexo C**) e peça para a pessoa ler em voz alta.
- O cronometrista começa a contar quando a pessoa termina de ler.
- Se a pessoa ficar em silêncio: **“O que você está pensando agora?”**
- Se pedir ajuda: **“O que você faria se estivesse sozinho(a)?”**
- Se travar por mais de **2 minutos**, anote **“não concluiu”** e passe para a próxima. Isso é um resultado, não um fracasso.

### Depois de cada tarefa
- **“De 1 a 7, sendo 1 muito difícil e 7 muito fácil, quão fácil ou difícil foi esta tarefa?”**

### Encerramento
- **“O que foi mais difícil? O que você achou mais fácil? Se pudesse mudar uma coisa no sistema, o que mudaria?”**
- **“Muito obrigado! Sua participação vai ajudar a melhorar o sistema.”**

> **Regra de ouro:** não ajude. Não aponte para a tela, não diga “está quase”, não faça cara de aflição. Cada vez que você ajuda, perde a chance de descobrir um problema.

### Teste do manual (opcional)
Se o participante não concluiu alguma tarefa, entregue o **manual do usuário do BE-Desk** (`docs/index.html` ou `/manual/`) e peça que tente de novo usando o manual. Anote na ficha (Anexo D) se ele conseguiu: isso mostra se o manual está claro.

---

## Referências

- KRUG, S. *Não me faça pensar: atualizado*. 3. ed. Rio de Janeiro: Alta Books, 2014.
- NIELSEN, J. *Thinking Aloud: The #1 Usability Tool*. Nielsen Norman Group, 2012. Disponível em: https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/.
- SAURO, J.; DUMAS, J. S. Comparison of three one-question, post-task usability questionnaires. In: *Proceedings of CHI 2009*. New York: ACM, 2009. p. 1599-1608.

---

## Anexo A — Termo de consentimento

Eu, __________________________________________________, concordo em participar do teste de usabilidade do sistema **BE-Desk**, desenvolvido por estudantes do curso Técnico em Informática para Internet do IFRN Campus São Paulo do Potengi.

Fui informado(a) de que:
- minha participação é voluntária e posso desistir a qualquer momento, sem nenhum prejuízo;
- o objetivo é avaliar o sistema, e não o meu desempenho;
- minhas respostas serão usadas apenas para fins didáticos e meu nome não será divulgado;
- não serão feitas gravações de imagem ou voz.

> **Participante menor de 18 anos:** o termo também deve ser assinado pelo(a) responsável.

_______________________________________________  
Assinatura do(a) participante

_______________________________________________  
Assinatura do(a) responsável (se menor de idade)

Data: ____/____/________

---

## Anexo B — Questionário de perfil (Participantes P1, P2 e P3)

> Identidades preservadas pelos códigos **P1**, **P2** e **P3** conforme o Termo de Consentimento (Anexo A).

| Código | Idade | Uso de computador | Cadastros / formulários | Sistemas (SUAP, bancos, lojas) | Estudou / trabalhou com TI? | Pontos | Nível classificado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| **P1** | 37 anos | Todo dia | Todo dia | Todo dia | Sim | **7** | **Nível 3 · Avançado** |
| **P2** | 39 anos | Todo dia | Às vezes | Todo dia | Sim | **5** | **Nível 2 · Intermediário** |
| **P3** | 24 anos | Às vezes | Nunca / quase nunca | Às vezes | Não | **2** | **Nível 1 · Iniciante** |

> **Critério de classificação:** 0 ponto para “nunca”, 1 para “às vezes”, 2 para “todo dia” e +1 ponto se já estudou ou trabalhou com tecnologia (`0–2` = nível 1 · `3–5` = nível 2 · `6–7` = nível 3).

---

## Anexo C — Cartões de tarefa (BE-Desk)

Cartões aplicados nas sessões (entregues um por vez ao participante, mantendo o critério de sucesso **apenas** na cópia da equipe).

### Tarefa 1
> **Para o participante:**  
> “Você quer usar a **Piscina** do Bloco E nesta semana. Descubra quantas pessoas cabem lá e diga um horário livre pela manhã.”

- **Sucesso (só na cópia da equipe):** a pessoa informa corretamente a capacidade exibida no card da Piscina e aponta um horário livre (`+`) no turno da manhã na grade semanal.

---

### Tarefa 2
> **Para o participante:**  
> “Você soube que vai acontecer o **Torneio Interclasses de Futsal** no Bloco E e quer participar. Garanta a sua vaga.”

- **Sucesso (só na cópia da equipe):** a página do torneio exibe a confirmação “Você está inscrito desde...” e a contagem de inscritos é atualizada.

---

### Tarefa 3
> **Para o participante:**  
> “Você não vai mais poder ir ao **Torneio Interclasses de Futsal**. Libere a sua vaga para outra pessoa.”

- **Sucesso (só na cópia da equipe):** a inscrição é desfeita e o aviso “Você está inscrito desde...” deixa de aparecer na página do torneio.

---

### Tarefa 4
> **Para o participante:**  
> “Você e seus amigos querem jogar vôlei no **Ginásio** em um horário livre pela manhã nesta semana. Peça o uso do espaço informando qual será a atividade e o motivo.”

- **Sucesso (só na cópia da equipe):** o pedido para um horário livre do Ginásio é enviado e aparece em “Minhas reservas” (em “Próximas reservas”) com o status “Pendente”.

---

### Tarefa 5
> **Para o participante:**  
> “O jogo de vôlei no **Ginásio** foi desmarcado. Libere esse horário para que outras pessoas possam usá-lo.”

- **Sucesso (só na cópia da equipe):** o pedido deixa de aparecer em “Próximas reservas” e passa a constar no “Histórico” com o status “Cancelada”.

---

## Anexo D — Fichas de observação (P1, P2 e P3)

### Participante P1 — Nível 3 (Avançado)

| Campo | Preenchimento | Campo | Preenchimento |
| :--- | :--- | :--- | :--- |
| **Participante:** | P1 *(nome preservado — Anexo A)* | **Nível:** | 3 (Avançado) |
| **Data e horário:** | 11/12/2026 | **Observador(a):** | Wallison e Igor |
| **Dispositivo:** | Computador | **Navegador:** | Firefox |

| Tarefa | Concluiu? | Tempo | Nota (1 a 7) | Onde travou / o que a pessoa disse |
| :--- | :--- | :---: | :---: | :--- |
| **T1** | ☑ sim | 45s | 7 | — |
| **T2** | ☑ sim | 23s | 7 | — |
| **T3** | ☑ sim | 30s | 7 | — |
| **T4** | ☑ sim | 40s | 7 | — |
| **T5** | ☑ sim | 14s | 7 | — |

- **Teste do manual:** não aplicado (todas as tarefas concluídas).
- **Conversa final:**
  - *O que foi mais difícil?* Nada foi difícil, porém cadastrar uma reserva.
  - *O que foi mais fácil?* Tarefa 1.
  - *O que você mudaria no sistema?* Impedir de fazer reserva no passado.

---

### Participante P2 — Nível 2 (Intermediário)

| Campo | Preenchimento | Campo | Preenchimento |
| :--- | :--- | :--- | :--- |
| **Participante:** | P2 *(nome preservado — Anexo A)* | **Nível:** | 2 (Intermediário) |
| **Data e horário:** | 11/12/2026 · 14:10 | **Observador(a):** | Igor |
| **Dispositivo:** | Computador | **Navegador:** | Chrome |

| Tarefa | Concluiu? | Tempo | Nota (1 a 7) | Onde travou / o que a pessoa disse |
| :--- | :--- | :---: | :---: | :--- |
| **T1** | ☑ sim | 2m01s | 7 | — |
| **T2** | ☑ sim | 43s | 7 | — |
| **T3** | ☑ sim | 33s | 6 | — |
| **T4** | ☑ sim | 1m07s | 6 | — |
| **T5** | ☑ sim | 15s | 7 | — |

- **Teste do manual:** não aplicado (todas as tarefas concluídas).
- **Conversa final:**
  - *O que foi mais difícil?* Tarefa 4.
  - *O que foi mais fácil?* Tarefa 3.
  - *O que você mudaria no sistema?* Na hora de selecionar o tipo de reserva, entre "evento" e "tipo de reserva".

---

### Participante P3 — Nível 1 (Iniciante)

| Campo | Preenchimento | Campo | Preenchimento |
| :--- | :--- | :--- | :--- |
| **Participante:** | P3 *(nome preservado — Anexo A)* | **Nível:** | 1 (Iniciante) |
| **Data e horário:** | 11/12/2026 · 14:35 | **Observador(a):** | Wallison |
| **Dispositivo:** | Computador | **Navegador:** | Chrome |

| Tarefa | Concluiu? | Tempo | Nota (1 a 7) | Onde travou / o que a pessoa disse |
| :--- | :--- | :---: | :---: | :--- |
| **T1** | ☑ sim | 1m15s | 7 | — |
| **T2** | ☑ com ajuda | 1m16s | 6 | Concluiu com ajuda/orientação. |
| **T3** | ☑ sim | 41s | 7 | — |
| **T4** | ☑ sim | 48s | 7 | — |
| **T5** | ☑ sim | 23s | 7 | — |

- **Teste do manual:** não aplicado (todas as tarefas concluídas).
- **Conversa final:**
  - *O que foi mais difícil?* Tarefa 2.
  - *O que foi mais fácil?* Tarefa 1.
  - *O que você mudaria no sistema?* Nada.

---

## Anexo E — Consolidação dos resultados

Preenchido pela equipe depois de todas as sessões (realizadas em **11/12/2026**).

### Resultado por tarefa e nível

Em cada célula: `quantos concluíram / quantos tentaram · tempo médio · nota média (1 a 7)`.

| Tarefa | Nível 1 · iniciante (P3) | Nível 2 · intermediário (P2) | Nível 3 · avançado (P1) |
| :--- | :--- | :--- | :--- |
| **T1** (Consultar capacidade e horário livre da Piscina) | `1/1 · 1m15s · 7,0` | `1/1 · 2m01s · 7,0` | `1/1 · 45s · 7,0` |
| **T2** (Inscrever-se no Torneio Interclasses de Futsal) | `1/1* · 1m16s · 6,0` | `1/1 · 43s · 7,0` | `1/1 · 23s · 7,0` |
| **T3** (Cancelar inscrição no torneio) | `1/1 · 41s · 7,0` | `1/1 · 33s · 6,0` | `1/1 · 30s · 7,0` |
| **T4** (Solicitar reserva no Ginásio) | `1/1 · 48s · 7,0` | `1/1 · 1m07s · 6,0` | `1/1 · 40s · 7,0` |
| **T5** (Cancelar reserva no Ginásio) | `1/1 · 23s · 7,0` | `1/1 · 15s · 7,0` | `1/1 · 14s · 7,0` |

> `\*` Concluiu com ajuda/orientação durante a sessão (P3). Síntese geral: **100% de conclusão (15/15 tarefas)**, tempo médio de **46,3s** por tarefa e nota média de facilidade de **6,8 / 7,0**.

### Problemas encontrados

| Problema | Quantas pessoas | Gravidade | Issue nº |
| :--- | :---: | :---: | :---: |
| Confusão entre "evento" e "Tipo de reserva" na tela de agendamento (T4) | 1 | Média | [#63](https://github.com/WallisonAndre/BE-Desk/issues/63) |
| Sistema permite fazer reserva em horários passados | 1 | Alta | [#64](https://github.com/WallisonAndre/BE-Desk/issues/64) |

> **No GitHub (`WallisonAndre/BE-Desk`):** cada problema encontrado virou uma issue com a label **`usabilidade`** no quadro Kanban do projeto ([Project BE-Desk](https://github.com/users/devigMurilo/projects/2)). Os arquivos completos da avaliação estão disponíveis também em [`docs/roteiro-testes-usabilidade.docx`](roteiro-testes-usabilidade.docx).
