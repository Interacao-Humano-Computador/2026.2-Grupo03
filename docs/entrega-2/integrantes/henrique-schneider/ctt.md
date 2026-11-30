# Árvore de Tarefas Concorrentes (CTT) – Henrique Schneider

## Tabela de contribuição

**Tabela 1 – Contribuições no artefato Árvore de Tarefas Concorrentes (CTT) – Henrique Schneider**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | Não se aplica (atividade individual) | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | Não se aplica (atividade individual) | — | — |
| Henrique Schneider Fernandes da Rosa | Modelo CTT da consulta da pontuação da CNH | [Árvore de Tarefas Concorrentes (CTT) – Henrique Schneider](ctt.md) | — |
| João Vitor Tavares de Sá Lima | Não se aplica (atividade individual) | — | — |

Fonte: elaborado pelo autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do artefato Árvore de Tarefas Concorrentes (CTT) – Henrique Schneider**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 30/11/2026 | 1.0 | Criação do modelo CTT da consulta da pontuação da CNH | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.1 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.2 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |

Fonte: elaborado pelo autor (2026).

## 1. Introdução

Este artefato modela com ConcurTaskTrees (CTT) a mesma tarefa da [HTA](hta.md), consultar a pontuação da CNH, para mostrar quem executa cada parte (usuário, sistema ou os dois) e as relações no tempo. O artefato foi criado em 30/11/2026, depois do prazo da Entrega 2 (27/09/2026). Ele é o material individual de Henrique Schneider e não substitui o artefato do grupo.

## 2. Fundamentação

O CTT distingue tarefas do usuário, do sistema, interativas e abstratas (Figura 1) e define operadores entre elas, como ativação, ativação com passagem de informação, escolha e concorrência (Figura 2).

??? quote "Figura 1 – Tipos de tarefa no CTT"

    ![Tipos de tarefa no CTT](../../../assets/fontes/bs-cap06-slide-25-ctt.jpg)

    Fonte: Barbosa e Silva (2010), slides do cap. 6, slide 25.

??? quote "Figura 2 – Relações entre tarefas no CTT"

    ![Relações entre tarefas no CTT](../../../assets/fontes/bs-cap06-slide-26-ctt-relacoes.jpg)

    Fonte: Barbosa e Silva (2010), slides do cap. 6, slide 26.

## 3. Modelo

A Figura 3 apresenta o modelo CTT da tarefa.

**Figura 3 – Modelo CTT da consulta da pontuação da CNH**

![Árvore CTT: autenticar, localizar a consulta, obter a situação e decidir o próximo passo, ligadas pelos operadores de ativação](arquivos/ctt-consulta-pontuacao.svg)

Fonte: elaborado pelo autor (2026), com a notação de Barbosa e Silva (2010, slides do cap. 6, slides 25 e 26).

## 4. Leitura do modelo

A Tabela 3 explica as relações usadas no modelo.

**Tabela 3 – Relações usadas no modelo**

| Relação | Operador | Por quê |
| --- | :---: | --- |
| Autenticar → Localizar a consulta | `[]>>` | A identidade obtida no login é passada para a consulta |
| Localizar → Obter a situação | `[]>>` | O serviço escolhido define os dados buscados |
| Obter a situação → Decidir | `>>` | A decisão só começa depois que o resultado aparece |
| Menu CNH ou cartão | `[]` | São caminhos alternativos para o mesmo serviço |
| Guardar ou procurar atendimento | `[]` | O usuário escolhe uma das duas saídas |
| Sair a qualquer momento | `[>` | A saída desativa a tarefa inteira |

Fonte: elaborado pelo autor (2026).

!!! warning "Ação de Henrique Schneider"
    **[AÇÃO DO INTEGRANTE: conferir no portal, com a própria conta, as tarefas do sistema marcadas no modelo.]**

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Interação Humano-Computador*: slides do capítulo 6 – Organização do espaço de problema. Rio de Janeiro: Elsevier, 2010.

## Agradecimentos e uso de IA generativa

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para desenhar o modelo, redigir a leitura e capturar as fotos dos slides. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).
