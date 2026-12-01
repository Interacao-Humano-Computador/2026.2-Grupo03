# Guia de estilo – João Vitor

## Tabela de contribuição

**Tabela 1 – Contribuições na página Guia de estilo – João Vitor**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | — | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | — | — | — |
| Henrique Schneider Fernandes da Rosa | Criação da página que sinaliza a pendência, para organizar o site | [Guia de estilo – João Vitor](guia-de-estilo.md) | — |
| João Vitor Tavares de Sá Lima | Documentação dos padrões visuais e de interação do protótipo de biometria | [Artefato](#interface) | — |

Fonte: elaborado pelo autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões da página Guia de estilo – João Vitor**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 30/11/2026 | 1.0 | Criação da página que sinaliza o artefato individual ainda não publicado | Henrique Schneider Fernandes da Rosa | João Vitor |
| 30/11/2026 | 1.1 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | João Vitor |
| 30/11/2026 | 1.2 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | João Vitor |
| 30/11/2026 | 2.0 | Inclusão do guia individual de biometria em seis partes | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |

Fonte: elaborado pelo autor (2026).

## 1. Introdução

Este guia organiza as decisões visuais e de interação do fluxo de **agendamento e gerenciamento de biometria**, do formulário no Portal Detran-DF ao atendimento simulado no WhatsApp. Foi consolidado em 30/11/2026 usando o protótipo da Entrega 7 e sua [especificação de alta fidelidade](../../../entrega-6/integrantes/joao-vitor/especificacao-alta-fidelidade.md). Ele serve como referência para manter o protótipo e conferir suas telas.

A estrutura segue as seis partes descritas por Barbosa e Silva (2010, cap. 8, seção 8.4, pp. 282–284). As Figuras 1 e 2 mostram a finalidade e a organização de um guia de estilo.

??? quote "Figura 1 – Finalidade do guia de estilo"

    ![Trecho sobre o registro de decisões de interface e de interação](../../principios-metas-e-guia/imagens/guia-de-estilo/01.jpg)

    Fonte: Barbosa e Silva (2010, cap. 8, seção 8.4, p. 282).


??? quote "Figura 2 – Estrutura comum do guia de estilo"

    ![Trecho com as partes de um guia de estilo](../../principios-metas-e-guia/imagens/guia-de-estilo/02.jpg)

    Fonte: Barbosa e Silva (2010, cap. 8, seção 8.4, p. 283).


## 2. Resultados de análise

O fluxo atende pessoas que precisam selecionar unidade, data e horário para a coleta de biometria e depois gerenciar o atendimento. O [cenário de Carlos](../../../entrega-2/perfil-e-tarefas/perfis-e-personas.md#cenario-carlos) ilustra a necessidade de reagendar diante de um conflito de horário. As tarefas T1 a T4 orientam os estados documentados. A atividade principal acontece no navegador e o lembrete representa a transição para a conversa simulada. [Roteiro da avaliação](../../../entrega-7/integrantes/joao-vitor/roteiro.md)

## 3. Elementos de interface {#interface}

A Tabela 3 reúne valores do CSS do protótipo. A Figura 3 mostra sua aplicação no formulário inicial.

**Tabela 3 – Padrões visuais implementados**

| Elemento | Regra observável |
| --- | --- |
| Tipografia | Arial, com Helvetica e sans-serif como alternativas. Texto base de 15 px e título principal de 32 px no layout de computador. |
| Cores | Azul `#003E70` para as ações principais. Verde `#16764A` para estados positivos, acompanhado de texto ou símbolo. Fundo claro `#F5F7FA` e linhas `#DCE4E9`. |
| Foco | Contorno de 3 px em `#C18D00`, com afastamento de 4 px nos elementos que recebem foco visível. |
| Estrutura | Cabeçalho institucional, caminho de navegação, indicador de três etapas e cartões de formulário. Largura máxima de 1.184 px no conteúdo de computador. |
| Ícones | O calendário identifica o campo de data. Ícones de confirmação e alerta acompanham a mensagem correspondente. Controles com ícone isolado devem ter nome acessível. |

Fonte: código HTML e CSS do [protótipo de biometria](../../../entrega-7/integrantes/joao-vitor/arquivos/prototipoBiometriaDetran.html).

**Figura 3 – Formulário inicial do agendamento**

![Formulário com indicação de etapa e campos sem valores escolhidos](../../../entrega-7/integrantes/joao-vitor/imagens/02-formulario-vazio.jpg)

Fonte: captura técnica do protótipo, registrada na [Entrega 7](../../../entrega-7/integrantes/joao-vitor/prototipo.md#captura-02).

## 4. Elementos de interação

O formulário segue Categoria → Unidade → Data → Horário. Uma alteração anterior limpa as escolhas dependentes. Em teclado, o foco aparece no controle ativo. O calendário permite navegar pelos dias disponíveis com as setas e pode ser fechado com Escape. Na revisão, **Editar dados** retorna ao formulário para correção.

A Figura 4 mostra como o protótipo lista a escolha de unidade, data, horário e telefone antes da confirmação.

**Figura 4 – Revisão dos dados do atendimento**

![Etapa de revisão com os dados escolhidos e ações de editar e confirmar](../../../entrega-7/integrantes/joao-vitor/imagens/04-revisao.jpg)

Fonte: captura técnica da [Entrega 7](../../../entrega-7/integrantes/joao-vitor/prototipo.md#captura-04).

## 5. Elementos de ação

A Tabela 4 reúne decisões sobre preenchimento, seleção e confirmação.

**Tabela 4 – Controles e respostas esperadas**

| Elemento | Diretriz |
| --- | --- |
| Seleção de categoria, unidade e horário | Rótulo permanece visível. Campo dependente indica o que precisa ser escolhido antes. |
| Calendário | Começa fechado e abre mediante ação da pessoa. Datas indisponíveis ficam desabilitadas. |
| WhatsApp | O rótulo solicita DDD e celular. Em erro de preenchimento, a mensagem aparece junto ao campo e o foco orienta a correção. |
| Avanço e retorno | **Continuar** leva à revisão. **Editar dados** permite corrigir. A confirmação é uma ação explícita. |
| Gerenciamento | **Confirmar presença**, **Reagendar** e **Cancelar** usam verbos diretos. A ação de cancelar pede confirmação e oferece a opção **Voltar**. |

Fonte: [especificação dos estados](../../../entrega-6/integrantes/joao-vitor/especificacao-alta-fidelidade.md#6-especificacao-das-telas-e-dos-estados) e versão HTML do protótipo.

## 6. Vocabulário e padrões

Usar **biometria** como nome do serviço, **unidade de atendimento** para o local e **número de WhatsApp** para o contato. Distinguir **agendamento confirmado**, obtido após a reserva, de **presença confirmada**, ação posterior no lembrete. Na conversa, **reagendar** altera a data ou o horário existente e **cancelar** encerra a marcação simulada. Quando uma regra visual mudar, atualizar o guia, a especificação e a captura da tela correspondente.

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Interação Humano-Computador*. Rio de Janeiro: Elsevier, 2010.

GRUPO 03. *Guia de estilo Detran-DF*. Brasília: Universidade de Brasília, 2026. [Guia coletivo](../../principios-metas-e-guia/guia-de-estilo.md).

## Agradecimentos e uso de IA generativa

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para criar esta página de pendência a partir das páginas publicadas. Nenhum conteúdo do artefato foi produzido. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, João Vitor usou o ChatGPT (OpenAI) para exteriorizar em seis partes as decisões já observáveis na especificação, no protótipo HTML e nas capturas.
