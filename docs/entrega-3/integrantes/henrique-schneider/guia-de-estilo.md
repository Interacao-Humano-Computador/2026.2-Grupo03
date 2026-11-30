# Guia de Estilo – Henrique Schneider

## Tabela de contribuição

**Tabela 1 – Contribuições no artefato Guia de Estilo – Henrique Schneider**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | Não se aplica (atividade individual) | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | Não se aplica (atividade individual) | — | — |
| Henrique Schneider Fernandes da Rosa | Organização das decisões de interface das duas tarefas na estrutura de seis partes, com paleta e tipos de tela | [Guia de Estilo – Henrique Schneider](guia-de-estilo.md) | — |
| João Vitor Tavares de Sá Lima | Não se aplica (atividade individual) | — | — |

Fonte: elaborado pelo autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do artefato Guia de Estilo – Henrique Schneider**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 30/11/2026 | 1.0 | Criação do guia de estilo individual na estrutura de Barbosa et al. (2021), com paleta, tipos de tela e rastreabilidade | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |
| 30/11/2026 | 1.1 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |
| 30/11/2026 | 1.2 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |

Fonte: elaborado pelo autor (2026).

## 1. Introdução

O artefato foi criado em 30/11/2026, depois do prazo da Entrega 3 (08/10/2026). Ele é o material individual de Henrique Schneider e não substitui o artefato do grupo. Ele registra as decisões de design que Henrique Schneider aplica às suas duas tarefas, organizadas na estrutura comum de um guia de estilo (Figuras 1 e 2).

??? quote "Figura 1 – O que é um guia de estilo"

    ![O que é um guia de estilo](../../../assets/fontes/bar2021-p257.jpg)

    Fonte: Barbosa et al. (2021, cap. 10, seç. 10.5, p. 257).

??? quote "Figura 2 – Estrutura comum de um guia de estilo"

    ![Estrutura comum de um guia de estilo](../../../assets/fontes/bar2021-p258.jpg)

    Fonte: Barbosa et al. (2021, cap. 10, seç. 10.5, p. 258).

### 1.1 Objetivo

Registrar as decisões para que apareçam da mesma forma nos protótipos da consulta de pontuação e do agendamento.

### 1.2 Organização e conteúdo

As seções 2 a 6 seguem a ordem da Figura 2; a seção 7 liga cada decisão à sua origem.

### 1.3 Público-alvo

Quem desenha ou implementa as telas das duas tarefas e quem avalia o protótipo.

### 1.4 Como utilizar

Consultar a seção do elemento antes de desenhar a tela e usar a Tabela 10 na revisão.

### 1.5 Como manter

Registrar cada mudança no histórico de versões, com o problema que a motivou.

## 2. Resultados de análise

### 2.1 Ambiente de trabalho do usuário

A Tabela 3 relaciona o ambiente de uso à consequência de cada característica no guia.

**Tabela 3 – Ambiente de uso e consequência no guia**

| Persona | Ambiente | Consequência |
| --- | --- | --- |
| [Beatriz](../../../entrega-2/integrantes/henrique-schneider/personas.md#beatriz) | Celular, em casa, à noite | Uma coluna, pré-requisitos antes do calendário |
| [Antônio](../../../entrega-2/integrantes/henrique-schneider/personas.md#antonio) | No carro parado, sinal instável | Resultado curto e retomada após queda |
| [Marta](../../../entrega-2/integrantes/henrique-schneider/personas.md#marta) | Computador do trabalho | Nome da conta sempre visível e comprovante para enviar |

Fonte: elaborado pelo autor (2026). Os canais e restrições estão em [Características da plataforma](caracteristicas-da-plataforma.md).

## 3. Elementos de interface

### 3.1 Disposição espacial e grid

A Tabela 4 define a disposição espacial das telas.

**Tabela 4 – Disposição espacial**

| Propriedade | Padrão |
| --- | --- |
| Tela de referência | Celular de 360 × 800 px; computador a partir de 1024 px |
| Faixas de adaptação | Celular abaixo de 768 px; tablet de 768 a 1023 px; computador a partir de 1024 px |
| Colunas | Uma no celular; formulários com até 640 px no computador |
| Margens | 16 px no celular; 32 px no computador |
| Espaçamento | 4, 8, 16, 24, 32 e 48 px |

Fonte: elaborado pelo autor (2026), com os valores aplicados na [especificação da alta fidelidade](../../../entrega-6/integrantes/henrique-schneider/especificacao-alta-fidelidade.md), que partem do [guia do grupo](../../principios-metas-e-guia/guia-de-estilo.md).

### 3.2 Janelas

Navegar na mesma janela. Diálogo apenas quando a decisão exige atenção imediata, como reserva expirada, com título, mensagem breve, botão de ação específico e opção de fechar.

### 3.3 Tipografia

A Tabela 5 traz a escala tipográfica.

**Tabela 5 – Escala tipográfica (Arial, Helvetica, sans-serif)**

| Uso | Tamanho no celular | Peso |
| --- | :---: | --- |
| Título da página | 28 px (32 px no computador) | Negrito |
| Título de seção | 24 px | Negrito |
| Subtítulo | 20 px | Negrito |
| Texto e botões | 16 px | Normal; botões em negrito |
| Ajuda | 14 px | Normal |

Fonte: elaborado pelo autor (2026), a partir da especificação da alta fidelidade.

### 3.4 Símbolos não tipográficos

Ícones sempre com rótulo; a marca do órgão aparece como texto, sem redesenho do brasão.

### 3.5 Cores

A Figura 3 mostra a paleta aplicada nas duas tarefas.

**Figura 3 – Paleta aplicada nas duas tarefas**

![Nove amostras de cor com nome, código hexadecimal e uso: primária, hover, texto, texto secundário, fundo, borda, sucesso, erro e atenção](arquivos/paleta.svg)

Fonte: elaborado pelo autor (2026), com os valores da especificação da alta fidelidade.

Cor nunca é o único sinal de estado: sucesso, pendência, erro e “sem vagas” têm texto ou ícone. O foco usa contorno azul de 3 px.

### 3.6 Animações

Só indicação de carregamento. Nenhuma animação decorativa nem carrossel automático.

### 3.7 Visualização de informações

Datas no formato DD/MM/AAAA, valores como R$ 1.234,56 e o total de pontos em destaque, acompanhado do que significa.

## 4. Elementos de interação

### 4.1 Estilos de interação

A Tabela 6 indica o estilo de interação de cada tarefa.

**Tabela 6 – Estilo por tarefa**

| Tarefa | Estilo | Motivo |
| --- | --- | --- |
| Consultar pontuação | Manipulação direta com um cartão de acesso | Um toque leva ao resultado |
| Agendar prova | Preenchimento guiado em passos | A ordem das decisões importa |

Fonte: elaborado pelo autor (2026).

### 4.2 Seleção de um estilo

Lista para escolher unidade; calendário para data; botões para horário. Ação indisponível explica o motivo.

### 4.3 Aceleradores

No computador, navegação completa por teclado, `Enter` ativa o botão principal e `Esc` fecha o diálogo.

## 5. Elementos de ação

### 5.1 Preenchimento de campos

A Tabela 7 define as regras de preenchimento dos campos.

**Tabela 7 – Campos**

| Campo | Regra |
| --- | --- |
| Busca de serviço | Rótulo “Buscar serviço”; sugere o nome específico enquanto a pessoa digita |
| Dados da conta | Reaproveitados do login; a tela não pede de novo |

Fonte: elaborado pelo autor (2026).

### 5.2 Seleção

Alvos de toque de pelo menos 44 × 44 px; dia sem vaga com texto, além da cor.

### 5.3 Ativação

Um botão principal por tela, com verbo e objeto (“Reservar horário”). “← Voltar” mantém as escolhas.

## 6. Vocabulário e padrões

### 6.1 Terminologia

A Tabela 8 fixa os termos usados na interface.

**Tabela 8 – Termos**

| Usar | Evitar |
| --- | --- |
| Pontos e validade da CNH | Prontuário |
| Agendar prova teórica | Marcação de exame teórico-técnico |
| Reservar horário | Confirmar slot |
| Pagar com PIX | Quitar guia, sem explicar a forma |

Fonte: elaborado pelo autor (2026).

### 6.2 Tipos de tela

A Figura 4 mostra os tipos de tela das duas tarefas.

**Figura 4 – Tipos de tela das duas tarefas**

![Dois esboços de celular: a tela de resultado da consulta, com total de pontos em destaque, significado, validade e comprovante; e a tela de agendamento, com aviso de pré-requisitos, unidade, calendário, horários, resumo e botão Reservar horário](arquivos/tipos-de-tela.svg)

Fonte: elaborado pelo autor (2026).

### 6.3 Sequências de diálogos

A Tabela 9 descreve as sequências de diálogos.

**Tabela 9 – Diálogos**

| Situação | Sequência |
| --- | --- |
| Horário reservado | Confirma o horário, mostra o prazo de 24 horas e leva ao pagamento |
| Reserva expirada | Diálogo com o motivo e o botão “Escolher novo horário”, sem recomeçar |
| Pagamento confirmado | Mostra o comprovante e o que levar no dia |

Fonte: elaborado pelo autor (2026), a partir da especificação da alta fidelidade.

## 7. Rastreabilidade das decisões

**Tabela 10 – Decisão, origem e verificação**

| Decisão | Origem | Como verificar |
| --- | --- | --- |
| Pré-requisitos antes do calendário | Relato de P1 e P2; [antecipação](principios-gerais.md#p6) | A pessoa cita o que precisa antes de escolher a data |
| Prazo de 24 horas visível | Entrevistas; [visibilidade](principios-gerais.md#p7) | A pessoa diz até quando pode pagar |
| Mesmo nome no menu e no cartão | Observação do portal; [consistência](principios-gerais.md#p4) | Não há dois rótulos para a consulta |
| Reserva expirada sem recomeçar | [Projeto para erros](principios-gerais.md#p9) | A pessoa retoma sem refazer a unidade |

Fonte: elaborado pelo autor (2026).

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da; SILVEIRA, Milene Selbach; GASPARINI, Isabela; DARIN, Ticianne; BARBOSA, Gabriel Diniz Junqueira. *Interação Humano-Computador e Experiência do Usuário*. Autopublicação, 2021.

## Agradecimentos e uso de IA generativa

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para organizar as decisões já registradas na especificação do protótipo, desenhar a paleta e os tipos de tela e montar as fotos do livro. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).
