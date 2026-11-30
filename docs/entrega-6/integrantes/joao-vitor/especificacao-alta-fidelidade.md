# Especificação do Protótipo de Alta Fidelidade – João Vitor

## Tabela de contribuição

**Tabela 1 – Contribuições na página Especificação da alta fidelidade – João Vitor**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | — | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | — | — | — |
| Henrique Schneider Fernandes da Rosa | Criação da página que sinaliza a pendência, para organizar o site | [Especificação da alta fidelidade – João Vitor](especificacao-alta-fidelidade.md) | — |
| João Vitor Tavares de Sá Lima | Especificação do fluxo de biometria: escopo, guia de estilo, telas, estados, tarefas e relação com os protótipos de papel e navegável | [Visão geral](index.md) | [Registros da avaliação](../../../entrega-7/integrantes/joao-vitor/relato.md#gravacoes) |

Fonte: elaborado pelo autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões da página Especificação da alta fidelidade – João Vitor**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 30/11/2026 | 1.0 | Criação da página que sinaliza o artefato individual ainda não publicado | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.1 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.2 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 2.0 | Elaboração da especificação do agendamento e gerenciamento de biometria, com fundamentação, fluxo, telas, estados e checklist | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |

Fonte: elaborado pelo autor (2026).

## 1. Introdução

Esta especificação documenta o protótipo de alta fidelidade do **agendamento e gerenciamento de biometria**. Ela foi elaborada em 30/11/2026 a partir do [storyboard](../../../entrega-5/integrantes/joao-vitor/storyboard.md), da [HTA do redesign](../../../entrega-5/integrantes/joao-vitor/hta-redesign.md), do [protótipo de papel](prototipo-papel.md) e da [versão navegável da Entrega 7](../../../entrega-7/integrantes/joao-vitor/prototipo.md). O documento registra retrospectivamente as decisões, as telas e os estados necessários às tarefas de avaliação.

O Plano de Ensino (Sales, 2026, cronograma das Etapas 6 e 7) situa o planejamento da avaliação de alta fidelidade na Entrega 6 e o relato da avaliação na Entrega 7. Esta página especifica a interface e suas respostas. O [planejamento da avaliação](planejamento-alta-fidelidade.md) e o [relato dos resultados](../../../entrega-7/integrantes/joao-vitor/relato.md) documentam o método e as sessões.

## 2. Fundamentação

Preece, Rogers e Sharp (2005, cap. 8, seção 8.2.4, pp. 265–266) descrevem a alta fidelidade como uma aproximação dos materiais e da experiência esperados no produto, conforme a Figura 1. Na seção 8.2.5, distinguem amplitude de funções e profundidade de interação (p. 266, Figura 2). O protótipo é **vertical**. Permite realizar um atendimento de biometria de ponta a ponta, inclusive revisar os dados e acompanhar suas alterações em dois canais simulados.

??? quote "Figura 1 – Prototipação de alta fidelidade"
    ![Trecho do livro sobre prototipação de alta fidelidade](../henrique-schneider/arquivos/fonte-preece-2005-pp265-266-alta-fidelidade.png)

    Fonte: Preece, Rogers e Sharp (2005, pp. 265–266).

??? quote "Figura 2 – Prototipação vertical e profundidade"
    ![Trecho do livro que distingue prototipação horizontal e vertical](../henrique-schneider/arquivos/fonte-preece-2005-p266-prototipacao-vertical.png)

    Fonte: Preece, Rogers e Sharp (2005, p. 266).

Barbosa e Silva (2010, cap. 10, seção 10.2.3, p. 358) explicam como telas e peças em papel podem representar mudanças de estado durante as tarefas (Figura 3). Aqui, o calendário, a revisão e as respostas da conversa ganham estados interativos. Para o teste de usabilidade, os autores relacionam objetivos, tarefas e observação do uso (seção 10.2.1, pp. 341–342, Figura 4). Por isso, a Seção 7 indica o estado inicial e o desfecho observável de cada tarefa.

??? quote "Figura 3 – Simulação de estados em papel"
    ![Trecho do livro sobre simulação de telas e partes móveis em papel](../henrique-schneider/arquivos/fonte-barbosa-silva-2010-p358-prototipacao-papel.png)

    Fonte: Barbosa e Silva (2010, p. 358).

??? quote "Figura 4 – Objetivos e tarefas no teste de usabilidade"
    ![Trecho do livro sobre objetivos e observação de tarefas em testes de usabilidade](../henrique-schneider/arquivos/fonte-barbosa-silva-2010-p341-teste-usabilidade.png)

    Fonte: Barbosa e Silva (2010, p. 341).

## 3. Escopo e decisões

A Tabela 3 delimita a parte do serviço representada e indica como a simulação funciona.

**Tabela 3 – Escopo do protótipo**

| Aspecto | Decisão | Origem |
| --- | --- | --- |
| Tarefa principal | Agendar coleta biométrica e associar um contato ao atendimento | Protótipo de papel, Figura 1. HTA, objetivos 2 a 4 |
| Gerenciamento | Confirmar presença, reagendar ou cancelar a partir do lembrete | Protótipo de papel, Figura 2. HTA, operações 4.4.1 a 4.4.3 |
| Dados de demonstração | Asa Norte, Taguatinga e Gama, horários fixos por unidade e três datas úteis seguintes, calculadas pela data de Brasília. Telefone e protocolo de demonstração | Configuração do protótipo HTML. Roteiro, tarefa T1 |
| Ambiente | Navegador em computador, com interface adaptável e conversa simulada na mesma página | Protótipo da Entrega 7 |
| Limites da implementação | Integração com Detran-DF, autenticação Gov.br, WhatsApp real e comprovante em PDF ficam fora do recorte. A reserva e a liberação da vaga são simuladas | HTA do redesign e registro de limitações da Entrega 7 |

Fonte: João Vitor (2026), a partir do protótipo de papel, da HTA e do protótipo HTML.

## 4. Requisitos visuais e de interação

A Tabela 4 liga as diretrizes do [Guia de Estilo do Detran-DF do grupo](../../../entrega-3/principios-metas-e-guia/guia-de-estilo.md) às decisões verificáveis na implementação. As cores e os tamanhos descritos são os da versão de demonstração.

**Tabela 4 – Guia de estilo aplicado à biometria**

| Aspecto | Aplicação | Evidência |
| --- | --- | --- |
| Identidade e organização | Cabeçalho institucional, caminho de navegação e indicador de três etapas. Ação principal em azul `#003E70`, retornos com contorno e estados de sucesso com texto e ícone | Guia, seções 3.1, 3.5 e 5.3. Capturas do formulário e da confirmação |
| Tipografia | Arial/Helvetica, título do portal de 32 px no layout de computador e níveis diferentes para títulos, campos e texto de apoio | Guia, seção 3.3. CSS do protótipo |
| Preenchimento progressivo | Campos vazios na entrada, rótulos visíveis e calendário fechado. Unidade depende da categoria, data depende da unidade e horário depende da data. Alterar uma seleção limpa as escolhas dependentes | Guia, seções 5.1 e 5.2. Captura do formulário vazio |
| Feedback e recuperação | Mensagem junto ao telefone inválido, foco no campo que precisa de correção e ação **Editar dados** na revisão. Cancelamento com confirmação explícita e opção de voltar | Guia, seções 3.2 e 5.1. Capturas da revisão e do cancelamento |
| Navegação por teclado | Foco visível, calendário com setas entre dias selecionáveis quando disponíveis e fechamento por Escape | Guia, seção 4.3. HTML e JavaScript do protótipo |

Fonte: João Vitor (2026), a partir do guia do grupo e da implementação.

## 5. Fluxo e relação com a análise de tarefas

A Figura 5 mostra a passagem do portal para a conversa simulada. Após confirmar, reagendar ou cancelar, a consulta do portal reflete o estado do mesmo atendimento. Quem abre a confirmação de cancelamento pode voltar e manter a marcação.

**Figura 5 – Fluxo de biometria entre o portal e o WhatsApp simulado**

![Fluxo do portal com formulário, revisão e sucesso, seguido de lembrete e três opções de gerenciamento](imagens/fluxo-biometria.svg)

Fonte: João Vitor (2026), a partir da HTA do redesign e da implementação.

## 6. Especificação das telas e dos estados

A Tabela 5 associa cada estado do protótipo a uma ação e a uma resposta observável. Os códigos da última coluna seguem a [HTA do redesign](../../../entrega-5/integrantes/joao-vitor/hta-redesign.md#3-objetivos-e-operacoes). A Figura 6 exemplifica a entrada do formulário.

**Tabela 5 – Telas do protótipo e transições**

| Tela ou estado | Entrada e ação | Resposta do protótipo | HTA |
| --- | --- | --- | --- |
| P1 – Entrada do portal | Abrir **Agendamento presencial**, **Novo agendamento** e **Atendimento presencial** | Abre o formulário de agendamento | 2.1 |
| P2 – Formulário | Selecionar **Biometria**, unidade, data e horário. Informar celular com DDD e 11 dígitos | Habilita seleções em sequência. **Continuar** apresenta a revisão após validar campos e telefone | 3.1 a 3.3 |
| P3 – Revisão | Conferir serviço, unidade, data, horário e WhatsApp. Escolher **Editar dados** ou confirmar | Edição preserva o preenchimento. Confirmação cria um registro de demonstração | 4.1 e 4.2 |
| P4 – Sucesso | Conferir resumo e protocolo. Escolher **Continuar no WhatsApp** | Abre o lembrete simulado com os dados do atendimento. A tela também oferece exportação para calendário | 4.2 e 4.4 |
| W1 – Lembrete | Conferir a unidade e o horário. Escolher confirmar presença, reagendar ou cancelar | Abre o estado correspondente na conversa | 4.4 |
| W2 – Presença | Escolher **Confirmar presença** | Exibe a confirmação de presença e mantém a unidade, a data e o horário | 4.4.1 |
| W3 – Reagendamento | Escolher nova data ou horário e confirmar, ou voltar sem alterar | Em caso de confirmação, atualiza a conversa e a consulta no portal e informa a liberação simulada da vaga anterior | 4.4.2 |
| W4 – Cancelamento | Escolher **Cancelar**. Selecionar **Voltar** ou **Sim, cancelar** | Mantém a marcação se o usuário voltar. Ao confirmar, atualiza o estado para **Cancelado** e informa a liberação simulada da vaga | 4.4.3 |
| P5 – Consulta | Voltar ao portal após uma ação no chat | Mostra o protocolo, a situação e os dados do atendimento na sessão atual | 4 |

Fonte: João Vitor (2026), a partir do protótipo HTML e da HTA do redesign.

**Figura 6 – Formulário de agendamento no estado inicial**

![Formulário inicial com a categoria por selecionar e campos de unidade, data e horário indisponíveis](../../../entrega-7/integrantes/joao-vitor/imagens/02-formulario-vazio.jpg)

Fonte: João Vitor (2026), captura do protótipo de alta fidelidade da Entrega 7.

## 7. Estados necessários para as tarefas do teste

A Tabela 6 operacionaliza o [roteiro da Entrega 7](../../../entrega-7/integrantes/joao-vitor/roteiro.md#tarefas). O mesmo agendamento serve de base para T2 a T4. O protótipo guarda o estado na memória da página, então o avaliador preserva a sessão entre as tarefas e reinicia pelo comando **Novo teste** antes de outra sessão. O clique em **Continuar no WhatsApp** simula a passagem até o lembrete.

**Tabela 6 – Estado inicial e critério de conclusão por tarefa**

| Tarefa | Estado inicial | Critério de conclusão |
| --- | --- | --- |
| T1 – Agendar | P1, sessão nova e sem atendimento | Agendamento confirmado com Biometria, Asa Norte, primeira data disponível, 09h00 e contato fictício indicado no roteiro |
| T2 – Confirmar presença | W1, com o agendamento criado em T1 | Mensagem de presença confirmada, com os mesmos dados do atendimento |
| T3 – Reagendar | W1 ou menu de gerenciamento de W2, com atendimento ativo | Segunda data disponível, 15h00 e aviso de que a vaga anterior foi liberada. A consulta mostra os novos dados |
| T4 – Cancelar | Menu de gerenciamento, com atendimento ativo | Primeiro, **Voltar** preserva a marcação. Depois, **Sim, cancelar** exibe a confirmação e a consulta mostra o estado **Cancelado** |

Fonte: João Vitor (2026), a partir do roteiro da avaliação de alta fidelidade.

Se T1 for interrompida e for preciso preparar um agendamento de apoio para as demais tarefas, o roteiro orienta a registrar a intervenção.

## 8. Correspondência com o protótipo de papel e evidências

A Tabela 7 indica como os desenhos em papel viraram estados interativos. A Figura 7 mostra o resultado do ramo de reagendamento na versão navegável.

**Tabela 7 – Decisões da passagem do papel para a versão navegável**

| No protótipo de papel | Na versão de alta fidelidade | Evidência |
| --- | --- | --- |
| Categoria e campos de local, data, horário e contato | Seleções dependentes, validação do telefone e revisão com os dados escolhidos | [Formulário preenchido](../../../entrega-7/integrantes/joao-vitor/prototipo.md#captura-03) e [revisão](../../../entrega-7/integrantes/joao-vitor/prototipo.md#captura-04) |
| Lembrete com data e horário e três ações | Conversa simulada recebe os dados do portal e exibe as três opções | [Lembrete](../../../entrega-7/integrantes/joao-vitor/prototipo.md#captura-06) |
| Calendário para nova data e mensagem de vaga liberada | Escolha de novo horário, atualização da marcação e liberação simulada da vaga anterior | [Reagendamento concluído](../../../entrega-7/integrantes/joao-vitor/prototipo.md#captura-08) |
| Pergunta antes do cancelamento e resposta ao confirmar | Confirmação em dois passos, com opção de manter a marcação | [Decisão de cancelar](../../../entrega-7/integrantes/joao-vitor/prototipo.md#captura-09) e [resposta final](../../../entrega-7/integrantes/joao-vitor/prototipo.md#captura-10) |

Fonte: João Vitor (2026), a partir dos desenhos em papel e das capturas da Entrega 7.

**Figura 7 – Reagendamento confirmado na conversa simulada**

![Conversa com a nova data e o novo horário de atendimento e confirmação de liberação da vaga anterior](../../../entrega-7/integrantes/joao-vitor/imagens/08-whatsapp-reagendado.jpg)

Fonte: João Vitor (2026), captura do protótipo de alta fidelidade da Entrega 7.

A Entrega 6 tem o [piloto do protótipo de papel](video-avaliacao.md) publicado. A sessão definitiva e seu relato seguem sem registro nessa página. A correspondência acima documenta decisões observáveis nos dois protótipos. As [sessões de alta fidelidade de 14/11/2026](../../../entrega-7/integrantes/joao-vitor/relato.md#gravacoes) têm registro próprio. O caso de reagendamento de P03 está no relato da Entrega 7, e o cancelamento está documentado como capacidade da interface.

## 9. Checklist de construção

A Tabela 8 distingue estados demonstrados pela interface de aspectos que ainda precisam de comprovação acadêmica ou ajuste.

**Tabela 8 – Conferência do protótipo e pendências**

| Item | Situação | Evidência ou ação |
| --- | --- | --- |
| Formulário vazio na entrada, validação e revisão editável | Implementado | Capturas 2 a 4 da [versão navegável](../../../entrega-7/integrantes/joao-vitor/prototipo.md#capturas) |
| Sucesso e continuidade pelo lembrete | Implementado | Capturas 5 a 7 da mesma página |
| Reagendamento, desistência da alteração e cancelamento | Implementado | Capturas 8 a 10 e operação de retorno no protótipo |
| Controle de acessibilidade | Parcial | Foco visível e navegação de calendário implementados. Conferir contraste, alvos de toque e leitura por tecnologia assistiva antes de declarar conformidade |
| Evidência da sessão definitiva do protótipo de papel | Pendente | **[AÇÃO DO INTEGRANTE: João Vitor deve vincular a gravação e o relato se realizou a sessão definitiva, ou registrar sua ausência.]** |
| Revisão deste documento | Pendente | **[AÇÃO DO INTEGRANTE: outro integrante deve revisar a especificação e registrar a revisão no histórico.]** |

Fonte: João Vitor (2026), a partir do protótipo e dos registros das Entregas 6 e 7.

## 10. Protótipo construído

A versão em HTML, CSS e JavaScript pode ser testada no [navegador](../../../entrega-7/integrantes/joao-vitor/prototipo.md#prototipo-interativo) ou baixada como [ZIP para executar localmente](../../../entrega-7/integrantes/joao-vitor/arquivos/prototipoBiometriaDetran.zip). O foco desta especificação é o percurso de biometria com dados simulados. Na HTA, as operações de autenticação e emissão do comprovante em PDF fazem parte da proposta mais ampla. A versão navegável começa no portal de demonstração e usa o resumo do atendimento e uma exportação de calendário.

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Interação humano-computador*. Rio de Janeiro: Elsevier, 2010.

GRUPO 03. *Guia de Estilo do Detran-DF*. Brasília: Universidade de Brasília, 2026. Entrega 3 do projeto de Interação Humano-Computador.

LIMA, João Vitor Tavares de Sá. *HTA do redesign, protótipo de papel e protótipo de alta fidelidade do agendamento e gerenciamento de biometria*. Brasília: Universidade de Brasília, 2026. Entregas 5 a 7 do projeto de Interação Humano-Computador.

PREECE, Jennifer; ROGERS, Yvonne; SHARP, Helen. *Design de interação*: além da interação homem-computador. Porto Alegre: Bookman, 2005.

SALES, André Barros de. *Plano de Ensino*: Interação Humano Computador (FGA0173), 02/2026, Turma 01, v1. Brasília: Universidade de Brasília, 2026.

## Agradecimentos e uso de IA generativa

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para criar esta página de pendência a partir das páginas publicadas. Naquela versão, a página registrava a pendência. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, João Vitor utilizou o ChatGPT (OpenAI) para organizar e redigir a especificação a partir de seus artefatos existentes, relacionar a implementação às fontes de IHC, conferir as referências e produzir o diagrama do fluxo. A autoria acadêmica e a conferência do conteúdo cabem ao integrante.
