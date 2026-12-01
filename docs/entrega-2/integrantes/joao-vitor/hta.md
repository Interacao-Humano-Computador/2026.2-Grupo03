# HTA – João Vitor

## Tabela de contribuição

**Tabela 1 – Contribuições na página HTA – João Vitor**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | — | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | — | — | — |
| Henrique Schneider Fernandes da Rosa | Criação da página que sinaliza a pendência, para organizar o site | [HTA – João Vitor](hta.md) | — |
| João Vitor Tavares de Sá Lima | Modelagem da localização e consulta de CFCs credenciados | [Artefato](#diagrama) | — |

Fonte: elaborado pelo autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões da página HTA – João Vitor**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 30/11/2026 | 1.0 | Criação da página que sinaliza o artefato individual ainda não publicado | Henrique Schneider Fernandes da Rosa | João Vitor |
| 30/11/2026 | 1.1 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | João Vitor |
| 30/11/2026 | 2.0 | Inclusão do diagrama, dos planos de execução e da tabela da HTA | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |

Fonte: elaborado pelo autor (2026).

## 1. Introdução

Esta Análise Hierárquica de Tarefas (HTA) detalha a **localização e consulta de Centros de Formação de Condutores (CFCs) credenciados**. A [matriz da Entrega 2](../../contribuicoes.md) atribui essa tarefa a João Vitor. Esta versão foi documentada em 30/11/2026, após o prazo original.

O caso de uso parte de uma pessoa que quer identificar, em fonte oficial, um CFC no Distrito Federal. A [página institucional de CFCs](https://www.detran.df.gov.br/centro-de-formacao-de-condutores-cfc-html) apresenta a seção **Consultar Empresas Credenciadas** e conduz ao [Portal de Serviços](https://portal.detran.df.gov.br/). O destino retornou erro de acesso nesta conferência. A etapa de localizar o centro representa a leitura esperada da relação quando disponível. Os filtros, os dados retornados e a exigência de autenticação ainda precisam de conferência no portal.

## 2. Fundamentação

A HTA decompõe um objetivo em operações e utiliza planos para explicitar a ordem e as condições de execução. O conceito de plano está na Figura 1.

??? quote "Figura 1 – Plano de execução na HTA"

    ![Trecho sobre as condições e a ordem de execução das operações em um plano de HTA](../../../assets/fontes/bs10-p193-hta-plano.jpg)

    Fonte: Barbosa e Silva (2010, cap. 6, p. 193).


## 3. Diagrama {#diagrama}

A Figura 2 mostra o objetivo de consulta e seus três subobjetivos. A Tabela 3 descreve as operações de cada ramo.

**Figura 2 – Diagrama HTA da consulta de CFCs**

[![Diagrama com os ramos localizar a página, acessar a consulta e localizar o CFC](arquivos/hta-consulta-cfcs.svg)](arquivos/hta-consulta-cfcs.svg)

Fonte: modelagem documental da tarefa atribuída na Entrega 2, a partir de Detran-DF (2026) e Barbosa e Silva (2010, p. 193).

**Tabela 3 – Operações e resultados esperados da HTA**

| Código | Objetivo ou operação | Evidência ou condição |
| --- | --- | --- |
| 0 | Consultar CFCs credenciados | Objetivo da tarefa atribuída na Entrega 2. |
| 1 | Localizar a página de CFCs | A pessoa encontra a origem oficial da consulta. |
| 1.1 | Abrir a página de CFCs no site institucional | Página oficial localizada. |
| 1.2 | Encontrar a seção de consulta de empresas credenciadas | Rótulo e link identificados na página oficial. |
| 2 | Acessar a consulta | O Portal de Serviços responde à solicitação. |
| 2.1 | Abrir o link da consulta | Destino identificado como Portal de Serviços. |
| 2.2 | Aguardar e interpretar a resposta | A relação permite prosseguir quando acessível. O erro interrompe a consulta. |
| 3 | Localizar o CFC | A fase depende de uma resposta que permita consultar a relação. |
| 3.1 | Procurar o centro usando os dados disponíveis | Operação esperada, condicionada ao acesso à relação. |
| 3.2 | Conferir a identificação do CFC | A tarefa termina quando há um registro compatível. |

Fonte: Detran-DF (2026) e decomposição documental do objetivo.

## 4. Planos e condições

- **Plano 0:** executar 1, 2 e 3 em sequência. Se o portal retornar erro, tentar novamente a etapa 2 ou encerrar a consulta como inconclusiva.
- **Plano 1:** executar 1.1 e 1.2.
- **Plano 2:** executar 2.1 e 2.2.
- **Plano 3:** executar 3.1 e 3.2 se houver um registro correspondente. Se a busca terminar sem resultado, registrar que o centro não foi localizado na consulta disponível.

A [CTT da consulta](ctt.md) recorta a mesma tarefa para mostrar os papéis do usuário e do sistema. A [lista individual da HTA](lista-hta.md) contém os critérios usados para conferir objetivo, decomposição e planos.

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Interação Humano-Computador*. Rio de Janeiro: Elsevier, 2010.

DISTRITO FEDERAL. Departamento de Trânsito. *Centro de Formação de Condutores – CFCs*. Brasília, 2026. [Página de credenciados](https://www.detran.df.gov.br/centro-de-formacao-de-condutores-cfc-html). Acesso em: 30/11/2026.

## Agradecimentos e uso de IA generativa

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para criar esta página de pendência a partir das páginas publicadas. Nenhum conteúdo do artefato foi produzido. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, João Vitor usou o ChatGPT (OpenAI) para estruturar a HTA e desenhar o diagrama a partir da tarefa atribuída e das fontes documentais.
