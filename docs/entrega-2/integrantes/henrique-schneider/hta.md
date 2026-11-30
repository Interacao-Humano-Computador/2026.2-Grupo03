# Análise Hierárquica de Tarefas – Henrique Schneider

## Tabela de contribuição

**Tabela 1 – Contribuições no artefato Análise Hierárquica de Tarefas – Henrique Schneider**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | Não se aplica (atividade individual) | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | Não se aplica (atividade individual) | — | — |
| Henrique Schneider Fernandes da Rosa | Diagrama e tabela HTA da consulta da pontuação da CNH | [Análise Hierárquica de Tarefas – Henrique Schneider](hta.md) | — |
| João Vitor Tavares de Sá Lima | Não se aplica (atividade individual) | — | — |

Fonte: elaborado pelo autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do artefato Análise Hierárquica de Tarefas – Henrique Schneider**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 30/11/2026 | 1.0 | Criação da HTA da consulta da pontuação da CNH, com diagrama e tabela | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.1 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.2 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |

Fonte: elaborado pelo autor (2026).

## 1. Introdução

A tarefa é **consultar a pontuação e a validade da CNH** no Portal de Serviços do Detran-DF, a tarefa individual atribuída a Henrique Schneider na [matriz de contribuição da Entrega 2](../../contribuicoes.md). A persona de referência é [Antônio Ribeiro](personas.md#antonio). O artefato foi criado em 30/11/2026, depois do prazo da Entrega 2 (27/09/2026). Ele é o material individual de Henrique Schneider e não substitui o artefato do grupo.

## 2. Fundamentação

Na Análise Hierárquica de Tarefas, uma tarefa complexa é decomposta em objetivos, subobjetivos e operações, e o plano define a ordem em que os subobjetivos são alcançados (Figura 1).

??? quote "Figura 1 – Elementos da HTA e notação dos planos"

    ![Elementos da HTA e notação dos planos](../../../assets/fontes/bs-cap06-slide-17-hta.jpg)

    Fonte: Barbosa e Silva (2010), slides do cap. 6, slide 17.

## 3. Diagrama

A Figura 2 apresenta o diagrama HTA da tarefa.

**Figura 2 – Diagrama HTA da consulta da pontuação da CNH**

![Diagrama HTA com o objetivo 0, consultar a pontuação da CNH, e quatro subobjetivos: acessar o portal, localizar a consulta, consultar a situação e decidir o próximo passo](arquivos/hta-consulta-pontuacao.svg)

Fonte: elaborado pelo autor (2026), com a notação de Barbosa e Silva (2010, slides do cap. 6, slide 17).

## 4. Tabela da HTA

A Tabela 3 descreve o que dispara cada objetivo, a ação e o retorno esperado. O aviso de golpe, o menu CNH e o cartão Consulta CNH foram observados no portal em 29/11/2026; as etapas depois do login são **hipóteses**.

**Tabela 3 – HTA em tabela**

| Objetivo ou operação | Input | Ação | Feedback | Problema (H) e recomendação |
| --- | --- | --- | --- | --- |
| **0. Consultar a pontuação** 1>2>3>4 | Dúvida sobre pontos ou validade | Seguir o plano 0 | Situação compreendida | — |
| **1. Acessar o portal** 1>2 | Celular com internet | Seguir o plano 1 | Usuário identificado | — |
| 1.1 Abrir o portal e fechar o aviso | Endereço do portal | Tocar em “Entendi” | Página inicial visível | O aviso cobre a página até ser fechado; manter o botão visível sem rolar a tela |
| 1.2 Entrar com a conta gov.br | Botão “Fazer login” | Informar CPF e senha | Nome na tela (H) | Sessão que expira; avisar antes e permitir continuar |
| **2. Localizar a consulta** 1/2 | Página inicial | Escolher um caminho | Tela da consulta | Dois caminhos com nomes diferentes confundem; usar o mesmo nome nos dois |
| 2.1 Pelo menu CNH | Menu superior ou recolhido | Abrir o menu e escolher | Item destacado | No celular o menu fica recolhido |
| 2.2 Pelo cartão Consulta CNH | Lista de serviços mais acessados | Tocar no cartão | Tela da consulta (H) | — |
| **3. Consultar a situação** 1>2 | Tela da consulta | Seguir o plano 3 | Dados na tela (H) | — |
| 3.1 Abrir os dados da CNH | Botão de consulta (H) | Confirmar | Carregamento indicado (H) | Sem indicação de progresso o usuário repete o toque |
| 3.2 Ler pontos e validade | Resultado | Ler o total e a data | Entendimento (H) | Número sem explicação; mostrar o significado e o limite |
| **4. Decidir o próximo passo** 1/2 | Resultado lido | Escolher | Tarefa encerrada | — |
| 4.1 Guardar a informação | Resultado | Baixar ou fotografar | Arquivo salvo (H) | Oferecer o comprovante |
| 4.2 Procurar atendimento | Dúvida ou pendência | Abrir o Balcão Virtual | Canal aberto | Ligar o resultado ao canal certo |

Fonte: elaborado pelo autor (2026), no formato de objetivos, ações e feedback; “(H)” marca hipótese não observada.

## 5. Validação

A decomposição precisa ser conferida com a tela real e com um usuário.

!!! warning "Ação de Henrique Schneider"
    **[AÇÃO DO INTEGRANTE: percorrer a consulta no portal com a própria conta gov.br, sem publicar dados pessoais, e confirmar ou corrigir os itens marcados com (H).]**

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Interação Humano-Computador*: slides do capítulo 6 – Organização do espaço de problema. Rio de Janeiro: Elsevier, 2010.

DETRAN-DF. *Detran Digital*: Portal de Serviços do Departamento de Trânsito do Distrito Federal. Brasília, 2026. Disponível em: https://portal.detran.df.gov.br/. Acesso em: 29 nov. 2026.

## Agradecimentos e uso de IA generativa

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para desenhar o diagrama, redigir a tabela, observar a página inicial do portal e capturar a foto do slide. As etapas depois do login são hipóteses. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).
