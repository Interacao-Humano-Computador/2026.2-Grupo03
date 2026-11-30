# Modelo GOMS – Henrique Schneider

## Tabela de contribuição

**Tabela 1 – Contribuições no artefato Modelo GOMS – Henrique Schneider**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | Não se aplica (atividade individual) | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | Não se aplica (atividade individual) | — | — |
| Henrique Schneider Fernandes da Rosa | Modelo GOMS da consulta da pontuação da CNH, com métodos e regras de seleção | [Modelo GOMS – Henrique Schneider](goms.md) | — |
| João Vitor Tavares de Sá Lima | Não se aplica (atividade individual) | — | — |

Fonte: elaborado pelo autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do artefato Modelo GOMS – Henrique Schneider**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 30/11/2026 | 1.0 | Criação do modelo GOMS da consulta da pontuação da CNH | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.1 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.2 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |

Fonte: elaborado pelo autor (2026).

## 1. Introdução

Este artefato descreve com GOMS a mesma tarefa da [HTA](hta.md) e do [CTT](ctt.md), para explicitar os métodos alternativos e a regra que leva o usuário a escolher um deles. O artefato foi criado em 30/11/2026, depois do prazo da Entrega 2 (27/09/2026). Ele é o material individual de Henrique Schneider e não substitui o artefato do grupo.

## 2. Fundamentação

No GOMS, as tarefas são descritas por objetivos, operadores, métodos e regras de seleção (Figura 1).

??? quote "Figura 1 – Componentes do modelo GOMS"

    ![Componentes do modelo GOMS](../../../assets/fontes/bs-cap06-slide-22-goms.jpg)

    Fonte: Barbosa e Silva (2010), slides do cap. 6, slide 22.

## 3. Modelo

```text
GOAL 0: consultar a pontuação da CNH
  GOAL 1: entrar no portal
    OP. 1.1: abrir portal.detran.df.gov.br
    OP. 1.2: tocar em "Entendi" no aviso de golpe
    OP. 1.3: tocar em "Fazer login"
    OP. 1.4: informar CPF e senha da conta gov.br            (H)
  GOAL 2: abrir a consulta
    METHOD 2.A: pelo cartão "Consulta CNH"
      (SEL. RULE: o usuário vê o cartão na lista de serviços mais acessados)
      OP. 2.A.1: rolar até a lista
      OP. 2.A.2: tocar em "Consulta CNH"
    METHOD 2.B: pelo menu
      (SEL. RULE: o cartão não está visível ou o usuário prefere o menu)
      OP. 2.B.1: abrir o menu
      OP. 2.B.2: escolher "CNH"
      OP. 2.B.3: escolher o item de consulta                  (H)
  GOAL 3: conhecer a situação
    OP. 3.1: esperar o carregamento                           (H)
    OP. 3.2: localizar o total de pontos                      (H)
    OP. 3.3: comparar com o que espera e conferir a validade  (operador cognitivo)
```

## 4. Leitura do modelo

A Tabela 3 resume os métodos e as regras de seleção do modelo.

**Tabela 3 – Métodos e regras de seleção**

| Objetivo | Método | Quando é escolhido | Custo |
| --- | --- | --- | --- |
| 2. Abrir a consulta | Cartão | O cartão está à vista | Menos operadores |
| 2. Abrir a consulta | Menu | O cartão não está à vista, comum no celular | Mais um nível de escolha |

Fonte: elaborado pelo autor (2026). “(H)” marca passo não observado, porque depende de login.

!!! warning "Ação de Henrique Schneider"
    **[AÇÃO DO INTEGRANTE: confirmar com a própria conta os operadores marcados com (H).]**

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Interação Humano-Computador*: slides do capítulo 6 – Organização do espaço de problema. Rio de Janeiro: Elsevier, 2010.

DETRAN-DF. *Detran Digital*: Portal de Serviços do Departamento de Trânsito do Distrito Federal. Brasília, 2026. Disponível em: https://portal.detran.df.gov.br/. Acesso em: 29 nov. 2026.

## Agradecimentos e uso de IA generativa

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para redigir o modelo e capturar a foto do slide. Os passos depois do login são hipóteses. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).
