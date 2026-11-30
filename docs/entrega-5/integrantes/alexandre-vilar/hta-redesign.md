# HTA do Redesign – Alexandre Vilar

## Tabela de contribuição

**Tabela 1 – Contribuição no artefato HTA do Redesign – Alexandre Vilar**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | Detalhamento da proposta de agendamento e organização do PDF do redesign, com apoio de IA generativa | [Visão geral](index.md) | [Espaço da entrevista](video-entrevista.md) |

Fonte: elaborado a partir dos materiais fornecidos por Alexandre Vilar (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do artefato HTA do Redesign – Alexandre Vilar**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 25/10/2026 | 1.0 | Detalhamento da proposta de agendamento e organização do PDF do redesign | Alexandre Vilar, com apoio do ChatGPT | João Vitor |
| 25/10/2026 | 1.1 | Ligação aos resultados da entrevista e explicitação dos limites de validação | Alexandre Vilar, com apoio do ChatGPT | João Vitor |
| 10/11/2026 | 1.2 | Substituição do revisor genérico ou vazio por Gabriel Robson no histórico de versões | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 22/11/2026 | 1.3 | Inclusão da introdução, a partir da inspeção de Fagan da Entrega 8 | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 22/11/2026 | 1.4 | Troca do revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar e João Vitor no histórico de versões | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 29/11/2026 | 1.5 | Correção da tabela do histórico, que estava partida por uma linha em branco | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |
| 30/11/2026 | 1.6 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |
| 30/11/2026 | 1.7 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |

Fonte: registro desta versão (2026).

## Introdução

Esta página registra o artefato “HTA do Redesign”, de Alexandre Vilar, na Entrega 5 (relato da avaliação do storyboard e da análise de tarefas e planejamento da avaliação do protótipo de papel). Ela faz parte do material individual de Alexandre e está ligada à [visão geral](index.md) da entrega. A Seção 1 trata de “Objetivo e escopo”, a Seção 2 trata de “Árvore HTA”, a Seção 3 trata de “Objetivos e operações”, a Seção 4 trata de “Planos de execução” e a Seção 5 trata de “Entrada, sucesso e limites”.

## 1. Objetivo e escopo

**Objetivo 0:** agendar uma vistoria veicular para transferência de propriedade, escolhendo uma empresa credenciada, uma data e um horário.

Este HTA representa a proposta de melhoria apresentada no storyboard. O modelo ainda precisa ser validado; os campos exigidos, a autenticação e a integração com a agenda das empresas não foram implementados nesta atividade.

## 2. Árvore HTA

A Figura 1 mostra a árvore HTA do redesign.

**Figura 1 – Árvore HTA do redesign**

![HTA do redesign: acessar serviço, informar dados, escolher local e horário, revisar e confirmar, obter comprovante e orientações](arquivos/hta-redesign.png)

Fonte: HTA-Alexandre-REDESIGN, elaborado nesta atividade com apoio do ChatGPT (2026).

[Baixar HTA-Alexandre-REDESIGN.pdf](arquivos/HTA-Alexandre-REDESIGN.pdf).

## 3. Objetivos e operações

A Tabela 3 detalha os objetivos e as operações da proposta.

**Tabela 3 – Decomposição da proposta de agendamento**

| Tarefa | Subtarefas |
| --- | --- |
| 1. Acessar o serviço de agendamento | 1.1 Acessar o portal do Detran-DF.<br>1.2 Localizar o agendamento de vistoria.<br>1.3 Selecionar transferência de propriedade. |
| 2. Informar os dados necessários | 2.1 Consultar requisitos e documentos.<br>2.2 Informar os dados solicitados do veículo e do solicitante.<br>2.3 Enviar os dados e corrigir inconsistências. |
| 3. Escolher local, data e horário | 3.1 Consultar empresas credenciadas e selecionar o local.<br>3.2 Selecionar uma data disponível.<br>3.3 Selecionar um horário disponível. |
| 4. Revisar e confirmar o agendamento | 4.1 Conferir dados, endereço, data e horário.<br>4.2 Corrigir informações, se necessário.<br>4.3 Confirmar a solicitação. |
| 5. Obter comprovante e orientações | 5.1 Verificar a confirmação do agendamento.<br>5.2 Salvar o comprovante.<br>5.3 Consultar as orientações para comparecer. |

Fonte: HTA-Alexandre-REDESIGN (2026).

## 4. Planos de execução

A Tabela 4 descreve os planos de execução.

**Tabela 4 – Planos do HTA do redesign**

| Plano | Regra |
| --- | --- |
| 0 | Executar **1 → 2 → 3 → 4 → 5**. Encerrar quando o agendamento estiver confirmado e o comprovante e as orientações estiverem disponíveis. |
| 1 | Executar **1.1 → 1.2 → 1.3**. Se necessário, realizar a autenticação solicitada pelo portal antes de prosseguir. |
| 2 | Executar **2.1 → 2.2 → 2.3**. Se houver inconsistências, corrigir os dados e reenviar. Se faltar um requisito obrigatório, providenciá-lo antes de continuar. |
| 3 | Executar **3.1 → 3.2 → 3.3**. Se não houver disponibilidade, escolher outra data ou outro local. Ao mudar o local, selecionar novamente data e horário. |
| 4 | Executar **4.1**. Se houver informação incorreta, executar **4.2**, retornando à etapa correspondente, e revisar novamente. Com tudo correto, executar **4.3**. |
| 5 | Executar **5.1 → 5.2 → 5.3**. Se não houver confirmação, verificar o resultado da solicitação antes de tentar novamente, evitando duplicidade. |

Fonte: HTA-Alexandre-REDESIGN (2026).

## 5. Entrada, sucesso e limites

**Entrada:** necessidade de realizar a vistoria para transferência de propriedade e disponibilidade dos dados solicitados.

**Critério de sucesso:** o portal apresenta um agendamento confirmado, com identificação do veículo, empresa escolhida, endereço, data, horário e comprovante.

**Limite:** a tarefa termina na preparação para o comparecimento. A realização da vistoria e a conclusão da transferência ficam fora desse fluxo.

## Relação com os resultados da entrevista

Este modelo foi elaborado antes da entrevista. O [relatório pós-entrevista](relatorio-pos-entrevista.md) registra preferência de P01 pela proposta e recomenda avaliar as escolhas de local, data, horário e confirmação em um protótipo. A árvore permanece uma proposta; não há evidência de funcionamento ou validação integral do fluxo.

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da; SILVEIRA, Milene Selbach; GASPARINI, Isabela; DARIN, Ticianne; BARBOSA, Gabriel Diniz Junqueira. *Interação Humano-Computador e Experiência do Usuário*. 2021.

## Agradecimentos e uso de IA generativa

**Uso de IA generativa nesta página.** Em 25/10/2026, o ChatGPT (OpenAI) foi utilizado, a pedido de Alexandre Vilar, para apoiar a organização do conteúdo, a redação das páginas, a estruturação dos HTAs e a adaptação das perguntas do livro. O storyboard foi desenhado por Alexandre e mantido na versão fornecida. Não foram gerados dados de participantes, resultados ou registros de entrevistas. A responsabilidade pelo conteúdo e pela revisão é dos autores.

**Atualização com IA generativa em 25/10/2026.** O ChatGPT (OpenAI), a pedido de Alexandre Vilar, auxiliou na consolidação dos registros, na análise das transcrições do piloto e da entrevista e na atualização desta página. As interpretações e as recomendações são análises, não falas literais dos participantes. Não foram inventados dados pessoais, datas de sessão ou resultados.

Em 10/11/2026 e 15/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para substituir, no histórico de versões, o revisor genérico ou vazio por Gabriel Robson, indicado por Henrique Schneider como revisor, sem alterar o conteúdo da página.

Em 22/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para incluir a introdução, que apresenta as seções já existentes, a partir da inspeção de Fagan da Entrega 8, sem alterar o conteúdo do autor. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 22/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para trocar o revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar e João Vitor no histórico de versões; os revisores foram indicados por Henrique Schneider. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 29/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para juntar a tabela do histórico de versões, que aparecia partida em duas por uma linha em branco, sem alterar o conteúdo. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).
