# HTA do Redesign – João Vitor

## Tabela de contribuição

**Tabela 1 – Contribuição no artefato HTA do Redesign – João Vitor**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| João Vitor Tavares de Sá Lima | Elaboração da proposta de agendamento e gerenciamento de biometria | [Visão geral](index.md) | [Espaço do vídeo](video-entrevista.md) |

Fonte: material elaborado pelo responsável (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do artefato HTA do Redesign – João Vitor**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 25/10/2026 | 1.0 | Publicação da árvore, decomposição e planos do redesign | João Vitor Tavares de Sá Lima, com apoio do ChatGPT | Alexandre Vilar |
| 10/11/2026 | 1.1 | Substituição do revisor genérico ou vazio por Gabriel Robson no histórico de versões | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | João Vitor |
| 22/11/2026 | 1.2 | Inclusão da introdução, a partir da inspeção de Fagan da Entrega 8 | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | João Vitor |
| 22/11/2026 | 1.3 | Troca do revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar e João Vitor no histórico de versões | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | João Vitor |
| 29/11/2026 | 1.4 | Correção da tabela do histórico, que estava partida por uma linha em branco | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.5 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.6 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |

Fonte: registro desta versão (2026).

## Introdução

Esta página registra o artefato “HTA do Redesign”, de João Vitor, na Entrega 5 (relato da avaliação do storyboard e da análise de tarefas e planejamento da avaliação do protótipo de papel). Ela faz parte do material individual de João Vitor e está ligada à [visão geral](index.md) da entrega. A Seção 1 trata de “Objetivo e escopo”, a Seção 2 trata de “Árvore HTA”, a Seção 3 trata de “Objetivos e operações”, a Seção 4 trata de “Planos de execução” e a Seção 5 trata de “Entrada, sucesso e limites”.

## 1. Objetivo e escopo

**Objetivo 0:** agendar e gerenciar biometria no Portal Detran-DF.

O redesign mantém o fluxo de agendamento e amplia a etapa final para apoiar o gerenciamento posterior da marcação, especialmente quando o usuário recebe uma notificação prévia e precisa reconfirmar, reagendar ou cancelar.

## 2. Árvore HTA

A Figura 1 mostra a árvore HTA do redesign.

**Figura 1 – HTA do redesign de agendamento e gerenciamento de biometria**

![HTA do redesign de agendamento e gerenciamento de biometria](arquivos/hta-redesign-biometria.png)

Fonte: HTA redesign fornecido por João Vitor (2026).

## 3. Objetivos e operações

A Tabela 3 detalha os objetivos e as operações da proposta.

**Tabela 3 – Decomposição da proposta**

| Tarefa | Subtarefas |
| --- | --- |
| 1. Autenticar no portal | 1.1 Acessar a página de login.<br>1.2 Validar credenciais (Gov.br). |
| 2. Localizar o serviço de biometria | 2.1 Navegar pelo menu “Agendamentos”.<br>2.2 Utilizar a barra de busca. |
| 3. Definir local, data e horário | 3.1 Selecionar o posto de atendimento.<br>3.2 Escolher a data disponível no calendário.<br>3.3 Selecionar o turno e o horário. |
| 4. Confirmar, emitir e gerenciar agendamento | 4.1 Conferir os dados do agendamento.<br>4.2 Confirmar a marcação.<br>4.3 Baixar ou imprimir o comprovante (PDF).<br>4.4 Receber notificação prévia de reconfirmação. |
| 4.4. Gerenciar a notificação | 4.4.1 Reconfirmar presença ativa via mensagem.<br>4.4.2 Reagendar atendimento rápido via link.<br>4.4.3 Cancelar e liberar a vaga automaticamente. |

Fonte: árvore HTA do redesign fornecida pelo responsável (2026).

## 4. Planos de execução

A Tabela 4 descreve os planos de execução.

**Tabela 4 – Planos do HTA do redesign**

| Plano | Regra |
| --- | --- |
| 0 | Executar **1 → 2 → 3 → 4** para criar o agendamento; posteriormente, quando houver notificação, executar uma das alternativas de **4.4**. |
| 1 | Executar **1.1 → 1.2**. |
| 2 | Localizar o serviço por **2.1** ou **2.2**. |
| 3 | Executar **3.1 → 3.2 → 3.3**. |
| 4 | Executar **4.1 → 4.2 → 4.3** e, quando aplicável, **4.4**. |
| 4.4 | Escolher uma alternativa: **4.4.1** reconfirmar, **4.4.2** reagendar ou **4.4.3** cancelar. |

Fonte: organização textual baseada no HTA do redesign fornecido (2026).

## 5. Entrada, sucesso e limites

**Entrada:** usuário com necessidade de realizar biometria e condições para acessar o portal.

**Critério de sucesso do agendamento:** marcação confirmada com posto, data, horário e comprovante.

**Critério de sucesso do gerenciamento:** diante da notificação, o usuário consegue expressar sua decisão sem repetir desnecessariamente o fluxo de autenticação e localização do serviço.

**Limite:** os mecanismos de mensagem, link rápido e liberação automática de vaga são elementos da proposta e precisam ser avaliados; não são apresentados como funcionalidades implementadas.

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da; SILVEIRA, Milene Selbach; GASPARINI, Isabela; DARIN, Ticianne; BARBOSA, Gabriel Diniz Junqueira. *Interação Humano-Computador e Experiência do Usuário*. 2021.

## Agradecimentos e uso de IA generativa

Em 10/11/2026 e 15/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para substituir, no histórico de versões, o revisor genérico ou vazio por Gabriel Robson, indicado por Henrique Schneider como revisor, sem alterar o conteúdo da página. O uso de IA generativa pelos autores no conteúdo desta página.

Em 22/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para incluir a introdução, que apresenta as seções já existentes, a partir da inspeção de Fagan da Entrega 8, sem alterar o conteúdo do autor. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 22/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para trocar o revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar e João Vitor no histórico de versões; os revisores foram indicados por Henrique Schneider. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 29/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para juntar a tabela do histórico de versões, que aparecia partida em duas por uma linha em branco, sem alterar o conteúdo. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).
