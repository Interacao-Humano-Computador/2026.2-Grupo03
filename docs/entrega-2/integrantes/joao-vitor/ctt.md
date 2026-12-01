# CTT – João Vitor

## Tabela de contribuição

**Tabela 1 – Contribuições na página CTT – João Vitor**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | — | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | — | — | — |
| Henrique Schneider Fernandes da Rosa | Criação da página que sinaliza a pendência, para organizar o site | [CTT – João Vitor](ctt.md) | — |
| João Vitor Tavares de Sá Lima | Modelagem temporal e classificação das tarefas da consulta de CFCs | [Artefato](#modelo) | — |

Fonte: elaborado pelo autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões da página CTT – João Vitor**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 30/11/2026 | 1.0 | Criação da página que sinaliza o artefato individual ainda não publicado | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |
| 30/11/2026 | 1.1 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |
| 30/11/2026 | 2.0 | Inclusão do diagrama CTT e da leitura dos operadores | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |

Fonte: elaborado pelo autor (2026).

## 1. Introdução

A árvore ConcurTaskTrees (CTT) modela a mesma tarefa da [HTA da consulta de CFCs](hta.md). Ela descreve a sequência de ações e distingue o que cabe ao usuário, ao sistema e à interação entre eles. Esta versão foi documentada em 30/11/2026, após o prazo original da Entrega 2.

## 2. Fundamentação

A Figura 1 resume os quatro tipos de tarefa da CTT. A Figura 2 apresenta os operadores temporais, entre eles a ativação em sequência e a ativação com passagem de informação.

??? quote "Figura 1 – Tipos de tarefa no CTT"

    ![Tipos de tarefa: abstrata, de usuário, de interação e de sistema](../../../assets/fontes/bs-cap06-slide-25-ctt.jpg)

    Fonte: Barbosa e Silva (2010, material do cap. 6, slide 25).


??? quote "Figura 2 – Relações entre tarefas no CTT"

    ![Operadores temporais e representação gráfica das relações no CTT](../../../assets/fontes/bs-cap06-slide-26-ctt-relacoes.jpg)

    Fonte: Barbosa e Silva (2010, material do cap. 6, slide 26).


## 3. Modelo {#modelo}

A Figura 3 representa o percurso principal, do link oficial à leitura da resposta. A Tabela 3 interpreta os operadores e indica a condição da etapa final.

**Figura 3 – CTT da consulta de CFCs credenciados**

[![Árvore de tarefas com papéis e operadores dos ramos localizar a consulta, acessar o Portal de Serviços e conferir o centro](arquivos/ctt-consulta-cfcs.svg)](arquivos/ctt-consulta-cfcs.svg)

Fonte: modelagem documental a partir de Detran-DF (2026) e Barbosa e Silva (2010, material do cap. 6, slides 25 e 26).

**Tabela 3 – Leitura da sequência e dos operadores**

| Trecho | Operador | Interpretação |
| --- | --- | --- |
| Localizar a consulta → acessar o Portal de Serviços → conferir o centro | `>>` | A tarefa de conferir o centro só começa se o portal apresentar uma resposta utilizável. |
| Abrir a página → identificar o link | `>>` | Abrir a página é interação com o navegador. Localizar o link é uma tarefa perceptiva do usuário. |
| Acionar a consulta → exibir resposta | `[]>>` | A navegação iniciada pelo link informa ao navegador qual destino solicitar. Apresentar a resposta cabe ao sistema. |
| Procurar o CFC → conferir o registro | `>>` | A leitura e a confirmação da identificação dependem do registro encontrado. |

Fonte: comparação da [HTA](hta.md#diagrama) com a documentação oficial do ponto de acesso à consulta (Detran-DF, 2026).

O modelo deixa os controles internos da consulta a confirmar. Se o portal retornar erro ou se a relação ficar indisponível, a pessoa pode refazer o acesso ou terminar sem concluir a identificação, conforme o plano da HTA. A [lista individual da CTT](lista-ctt.md) registra os critérios de conferência da notação.

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Interação Humano-Computador*. Rio de Janeiro: Elsevier, 2010.

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Organização do espaço de problema*: slides do cap. 6 de Interação Humano-Computador. 2010.

DISTRITO FEDERAL. Departamento de Trânsito. *Centro de Formação de Condutores – CFCs*. Brasília, 2026. [Página de credenciados](https://www.detran.df.gov.br/centro-de-formacao-de-condutores-cfc-html). Acesso em: 30/11/2026.

## Agradecimentos e uso de IA generativa

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para criar esta página de pendência a partir das páginas publicadas. Nenhum conteúdo do artefato foi produzido. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, João Vitor usou o ChatGPT (OpenAI) para classificar as tarefas, desenhar a árvore e conferir a coerência dos operadores com a HTA.
