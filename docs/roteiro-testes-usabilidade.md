# Roteiro de Testes de Usabilidade — BE-Desk

**Turma:** InfoWeb 4V  
**Disciplina:** Projeto e Desenvolvimento de Sistemas para Internet — IFRN Campus São Paulo do Potengi

| Campo | Preenchimento | Campo | Preenchimento |
| :--- | :--- | :--- | :--- |
| **Sistema:** | BE-Desk | **Equipe:** | Elison, Wallison André e Igor Murilo |
| **Facilitador(a):** | | **Observador(a):** | |
| **Cronometrista:** | | **Local e datas:** | |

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

- [ ] Sistema **BE-Desk** funcionando, com dados fictícios e uma conta de teste para cada participante
- [ ] Navegador aberto na página inicial, sem senhas salvas da equipe
- [ ] Anexos A, B, C e D impressos (um conjunto por participante)
- [ ] Cronômetro e caneta
- [ ] Manual do usuário impresso ou aberto em outra aba (`docs/index.html`) para o teste do manual, no fim

> **Preparação dos dados fictícios no BE-Desk antes de cada sessão:**
> - **Acesso:** como o BE-Desk autentica via SUAP, se o participante for aluno ou servidor do campus, pode entrar com sua própria conta; caso seja um participante externo (sem SUAP), deixe a conta de teste já autenticada no navegador antes de iniciar as tarefas.
> - **Espaços:** cadastrar pelo menos o **Ginásio** e a **Sala de Jogos**, deixando horários livres e alguns horários ocupados/fixos no Ginásio na semana seguinte.
> - **Evento (T1 e T2):** cadastrar o evento futuro **"Torneio de Futsal"** com data, horário e espaço definidos, garantindo que o participante ainda não esteja inscrito nele.
> - **Reserva passada (T5):** cadastrar para a conta de cada participante **uma reserva aprovada em data passada** na **Sala de Jogos** e ainda sem avaliação, para que ela apareça disponível para avaliação.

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
Se o participante não concluiu alguma tarefa, entregue o **manual do usuário do BE-Desk** (`docs/index.html` ou `docs/manual-usuario.md`) e peça que tente de novo usando o manual. Anote na ficha (Anexo D) se ele conseguiu: isso mostra se o manual está claro.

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

## Anexo B — Questionário de perfil

**Código do participante (P1, P2…):** _________________________  
**Idade:** ____________________________________________________

| Pergunta | Nunca / quase nunca | Às vezes | Todo dia |
| :--- | :---: | :---: | :---: |
| Com que frequência você usa computador ou notebook? | ☐ | ☐ | ☐ |
| Com que frequência você faz cadastros ou preenche formulários em sites? | ☐ | ☐ | ☐ |
| Com que frequência você usa sistemas como SUAP, bancos ou lojas on-line? | ☐ | ☐ | ☐ |

Você já estudou ou trabalhou com tecnologia? &nbsp;&nbsp;&nbsp;&nbsp; ☐ Sim &nbsp;&nbsp;&nbsp;&nbsp; ☐ Não

> **Para a equipe classificar o nível:** some **0 ponto** para “nunca”, **1** para “às vezes” e **2** para “todo dia”, e mais **1 ponto** se já estudou ou trabalhou com tecnologia.  
> **0 a 2 pontos** = nível 1 (iniciante) · **3 a 5 pontos** = nível 2 (intermediário) · **6 ou 7 pontos** = nível 3 (avançado)

**Pontos:** ______ &nbsp;&nbsp;&nbsp;&nbsp; **Nível do participante:** &nbsp;&nbsp;&nbsp;&nbsp; ☐ 1 &nbsp;&nbsp;&nbsp;&nbsp; ☐ 2 &nbsp;&nbsp;&nbsp;&nbsp; ☐ 3

---

## Anexo C — Cartões de tarefa (BE-Desk)

Recorte e entregue um cartão por vez ao participante (mantendo o critério de sucesso **apenas** na cópia da equipe). As tarefas estão ordenadas da mais simples para a mais complexa e cobrem os requisitos principais do BE-Desk.

### Tarefa 1
> **Para o participante:**  
> “Você ficou sabendo que vai acontecer um **Torneio de Futsal** no Bloco E e quer se programar. Descubra em qual dia, horário e espaço ele vai acontecer.”

- **Sucesso (só na cópia da equipe):** a pessoa encontra o evento “Torneio de Futsal” (na listagem ou na tela de detalhes) e informa corretamente a data, o horário e o espaço exibidos.

---

### Tarefa 2
> **Para o participante:**  
> “Você decidiu ir ao **Torneio de Futsal**. Garanta a sua vaga nessa atividade.”

- **Sucesso (só na cópia da equipe):** a pessoa confirma a inscrição e a página do evento exibe a confirmação “Você está inscrito” (ou o selo “Inscrito” aparece no cartão do evento).

---

### Tarefa 3
> **Para o participante:**  
> “Você e sua turma querem fazer um treino de vôlei no **Ginásio** na semana que vem. Veja quando o espaço está livre e peça um horário disponível.”

- **Sucesso (só na cópia da equipe):** a pessoa abre a grade do Ginásio, avança para a semana seguinte, seleciona um horário livre (`+`), preenche título e motivo e conclui o pedido; o agendamento passa a constar em “Minhas Reservas” com status “Pendente”.

---

### Tarefa 4
> **Para o participante:**  
> “O treino de vôlei que você acabou de pedir foi adiado e vocês não vão mais usar o **Ginásio**. Desista desse pedido para liberar o horário.”

- **Sucesso (só na cópia da equipe):** a pessoa acessa “Minhas Reservas”, aciona o cancelamento da reserva do Ginásio, confirma no modal e o agendamento sai de “Próximas reservas” (passando para o “Histórico” como “Cancelada”).

---

### Tarefa 5
> **Para o participante:**  
> “Na semana passada você usou a **Sala de Jogos** e percebeu que o ambiente estava organizado, mas precisava de pequenos reparos. Deixe sua opinião e dê uma nota sobre como encontrou o espaço para avisar a coordenação.”

- **Sucesso (só na cópia da equipe):** a pessoa encontra o uso concluído da Sala de Jogos (pelo menu do perfil em “Minhas Avaliações” ou pelo histórico em “Minhas Reservas”), preenche a nota geral, os quatro critérios (limpeza, estrutura, organização e conservação), escreve um comentário e envia; a avaliação passa a aparecer em “Avaliações que você fez”.

---

## Anexo D — Ficha de observação

Uma ficha por participante, preenchida pelo observador.

| Campo | Preenchimento | Campo | Preenchimento |
| :--- | :--- | :--- | :--- |
| **Participante:** | | **Nível (1, 2 ou 3):** | |
| **Data e horário:** | | **Observador(a):** | |
| **Dispositivo (computador / celular):** | | **Navegador:** | |

| Tarefa | Concluiu? | Tempo | Nota (1 a 7) | Onde travou / o que a pessoa disse |
| :--- | :--- | :--- | :---: | :--- |
| **T1** | ☐ sim &nbsp; ☐ com ajuda &nbsp; ☐ não | | | |
| **T2** | ☐ sim &nbsp; ☐ com ajuda &nbsp; ☐ não | | | |
| **T3** | ☐ sim &nbsp; ☐ com ajuda &nbsp; ☐ não | | | |
| **T4** | ☐ sim &nbsp; ☐ com ajuda &nbsp; ☐ não | | | |
| **T5** | ☐ sim &nbsp; ☐ com ajuda &nbsp; ☐ não | | | |

### Teste do manual (se aplicado)

**Tarefa refeita com o manual:** ______ &nbsp;&nbsp;&nbsp;&nbsp; **Conseguiu?** ☐ sim &nbsp;&nbsp; ☐ não  
**Observação:** ________________________________________________________________________

### Conversa final

| Pergunta | Resposta |
| :--- | :--- |
| O que foi mais difícil? | |
| O que foi mais fácil? | |
| O que você mudaria no sistema? | |

---

## Anexo E — Consolidação dos resultados

Preenchido pela equipe depois de todas as sessões.

### Resultado por tarefa e nível

Em cada célula: `quantos concluíram / quantos tentaram · tempo médio · nota média (1 a 7)`.

| Tarefa | Nível 1 · iniciante | Nível 2 · intermediário | Nível 3 · avançado |
| :--- | :--- | :--- | :--- |
| **T1** (Consultar evento) | | | |
| **T2** (Inscrever-se em evento) | | | |
| **T3** (Solicitar reserva de espaço) | | | |
| **T4** (Cancelar reserva) | | | |
| **T5** (Avaliar espaço utilizado) | | | |

### Problemas encontrados

| Problema | Quantas pessoas | Gravidade | Issue nº |
| :--- | :---: | :---: | :---: |
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |

> **No GitHub (`WallisonAndre/BE-Desk`):** cada problema encontrado vira uma issue com a label **`usabilidade`** no quadro Kanban do projeto ([Project BE-Desk](https://github.com/users/devigMurilo/projects/2)). Os problemas mais graves são corrigidos em Pull Request, se der tempo; os demais ficam registrados para outro momento do projeto.
