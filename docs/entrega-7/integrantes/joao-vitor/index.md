# Entrega 7 – João Vitor

## Tabela de contribuição

**Tabela 1 – Minha contribuição neste artefato**

| Integrante | Contribuição | Atividade | Gravação |
| --- | --- | --- | --- |
| João Vitor | Organização dos materiais, protótipo de biometria e planejamento da avaliação | [Minha entrega](index.md) | [Gravações da avaliação](relato.md#gravacoes); [Apresentação](https://youtu.be/jrl9VZoDqqY) |

Fonte: elaboração do autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões**

| Data | Versão | Descrição | Autor | Revisor |
| --- | --- | --- | --- | --- |
| 14/11/2026 | 1.0 | Inclusão do protótipo navegável, materiais da avaliação e evidências de implementação | João Vitor | Alexandre Vilar |
| 15/11/2026 | 1.1 | Vinculação das gravações e atualização da situação da análise preliminar | João Vitor | Alexandre Vilar |
| 15/11/2026 | 1.2 | Atualização das datas de aplicação e da situação do relato com o complemento de P03 | João Vitor | Alexandre Vilar |
| 22/11/2026 | 1.3 | Troca do revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar no histórico de versões | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 30/11/2026 | 1.4 | Inclusão do vídeo de apresentação individual | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |

Fonte: registro desta versão (2026).

## 1. Introdução {#introducao}

Minha proposta é o **agendamento e gerenciamento da biometria no Portal Detran-DF**, com continuidade em uma simulação do WhatsApp. Transformei o fluxo do [protótipo de papel da Entrega 6](../../../entrega-6/integrantes/joao-vitor/prototipo-papel.md) em uma versão de alta fidelidade com campos interativos, revisão, confirmação e gerenciamento do atendimento.

Nesta área, organizei seis divisões no mesmo padrão da área individual de Alexandre: visão geral, planejamento DECIDE, roteiro e instrumentos, protótipo, relato dos resultados e lista de verificação.

**Situação da avaliação:** realizei as aplicações em 14/11/2026, com registros do piloto e de P01, P02 e P03. O [relato](relato.md#situacao) reúne o uso de think-aloud e inclui o complemento de P03: ao final, quis mudar a data e conseguiu reagendar. As capturas desta área documentam a implementação e ficam separadas dos vídeos das sessões.

## 2. Materiais individuais {#materiais}

Na Tabela 3, reuni os materiais da minha parte.

**Tabela 3 – Materiais da Entrega 7 de João Vitor**

| Material | Conteúdo | Acesso |
| --- | --- | --- |
| Planejamento DECIDE | Objetivos, perguntas, método, logística, ética, análise e cronograma | [Planejamento](planejamento.md) |
| Roteiro e instrumentos | Triagem, consentimento, tarefas T1–T4, observação e pós-teste | [Roteiro](roteiro.md) |
| Protótipo | Navegação dentro do Pages, download offline e capturas reais das telas | [Protótipo interativo](prototipo.md#prototipo-interativo) |
| Relato dos resultados | Vídeos, relato de think-aloud e consolidação de P01/P02/P03 | [Relato](relato.md) |
| Lista de verificação | Perguntas adaptadas, respostas documentais e links das evidências | [Verificação](verificacao.md) |
| Vídeo de apresentação | Apresentação dos materiais individuais da Entrega 7 | [Ver apresentação no YouTube](https://youtu.be/jrl9VZoDqqY) |

Fonte: organização do autor (2026).

## 3. Relação com a HTA e com o papel {#rastreabilidade}

A Tabela 4 relaciona as operações da [HTA do redesign](../../../entrega-5/integrantes/joao-vitor/hta-redesign.md) com os estados disponíveis na alta fidelidade, sem apresentar como implementadas operações que ficaram fora do protótipo.

**Tabela 4 – Rastreabilidade entre HTA, papel e alta fidelidade**

| Operação / objetivo da HTA | Papel da Entrega 6 | Estado implementado | Tarefa de avaliação |
| --- | --- | --- | --- |
| 2.1 Localizar o serviço | Início e acesso ao agendamento | Início → Agendamento → Atendimento presencial → Biometria | T1 |
| 3.1–3.3 Definir posto, data e horário | Formulário de biometria | Unidade, calendário e horário habilitados progressivamente | T1 |
| Informar contato da notificação | Campo de telefone no formulário | Celular fictício com DDD, validação e revisão | T1 |
| 4.1–4.2 Conferir e confirmar | Conferência e conclusão | Resumo com os dados escolhidos e tela de sucesso | T1 |
| 4.4 Receber lembrete | Primeira tela do WhatsApp | Conversa simulada aberta após a confirmação | T2–T4 |
| 4.4.1 Reconfirmar presença | Resposta de presença confirmada | Ação Confirmar presença e atualização da consulta | T2 |
| 4.4.2 Reagendar | Nova data e horário na conversa | Formulário de reagendamento e resposta com nova marcação | T3 |
| 4.4.3 Cancelar | Confirmação antes do cancelamento | Sim, cancelar / Voltar e estado Cancelado | T4 |
| 1.1–1.2 Autenticação, 2.2 Busca e 4.3 PDF | Previstos na HTA | Não implementados: não há Gov.br, busca funcional ou comprovante PDF; há resumo e evento de calendário | Fora de T1–T4 |

Fonte: HTA e [papel de João Vitor](../../../entrega-6/integrantes/joao-vitor/prototipo-papel.md), confrontados com a implementação desta versão (2026).

## 4. Execução e responsabilidades {#gestao}

A Tabela 5 separa a organização já documentada das atividades que dependem da avaliação.

**Tabela 5 – Situação das atividades da minha parte**

| Atividade | Responsável | Início | Fim | Registro / situação |
| --- | --- | --- | --- | --- |
| Integração do protótipo e organização da Entrega 7 | João Vitor | 14/11/2026 | 14/11/2026 | [Protótipo e capturas](prototipo.md#capturas) |
| Adaptação do DECIDE e dos instrumentos | João Vitor | 14/11/2026 | 14/11/2026 | [Planejamento](planejamento.md) e [roteiro](roteiro.md) |
| Registro apresentado como piloto | João Vitor; participação externa a confirmar | 14/11/2026 | 14/11/2026 | [Demonstração narrada e limites](relato.md#piloto) |
| Registros P01, P02 e P03 | João Vitor e pessoas identificadas pelos códigos | 14/11/2026 | 14/11/2026 | [Vídeos e relato das aplicações](relato.md#gravacoes); inclui complemento de P03 |
| Revisão por outro integrante | Revisor a confirmar | Pendente | Pendente | Histórico de versões |

Fonte: situação informada pelo autor e artefatos desta versão (2026). As datas de avaliação da Entrega 6 continuam registradas como planejamento anterior, não como execução.

## 5. Organização, gravações e apresentação {#reunioes}

Vinculei os [quatro registros fornecidos](relato.md#gravacoes). As datas de aplicação estão confirmadas como 14/11/2026. A ata de organização, as autorizações e a apresentação específica da Entrega 7 ainda precisam de confirmação documental. O [vídeo já vinculado à Entrega 6](../../../entrega-6/integrantes/joao-vitor/video-avaliacao.md) pertence à etapa anterior e não comprova a realização da alta fidelidade.

## 6. Próximas atividades {#pendencias}

1. Completar a logística e a caracterização do vídeo apresentado como piloto.
2. Complementar o registro de P03 com o trecho e a nova data, caso sejam detalhados posteriormente.
3. Conferir os estados visuais e a aplicação efetiva de T3/T4.
4. Complementar registros, autorizações, perfil agregado e pós-teste quando disponíveis.
5. Receber revisão humana e vincular a apresentação específica da Entrega 7.

## Referências

BARBOSA, Simone Diniz Junqueira et al. **Interação Humano-Computador e Experiência do Usuário.** 1. ed. Autopublicação, 2021. Seções 7.4 (p. 126–128), 11.7 (p. 258–263), 11.8 (p. 264) e 12.2.1 (p. 288–290).

SALES, André Barros de. **Plano de Ensino de Interação Humano-Computador, 2026.2.** Universidade de Brasília, 2026. [Documento do projeto](../../../disciplina/plano-de-ensino.md).

JOÃO VITOR. **Planejamento da avaliação do protótipo de alta fidelidade – Entrega 6.** 2026. [Planejamento anterior](../../../entrega-6/integrantes/joao-vitor/planejamento-alta-fidelidade.md).

## Agradecimentos e uso de IA generativa

Utilizei o ChatGPT (OpenAI) como apoio à implementação do protótipo em HTML, CSS e JavaScript, à organização das páginas, à adaptação dos instrumentos e à verificação técnica dos arquivos e links. A estrutura da área de Alexandre Vilar serviu como referência de organização. As capturas do meu protótipo foram produzidas em execução técnica; não são registros de avaliação com participantes. O apoio de IA não substitui a revisão humana nem a realização do piloto e das sessões. A responsabilidade pelo conteúdo publicado e por sua conferência acadêmica é minha.

Em 15/11/2026, o ChatGPT apoiou a revisão da redação e das tabelas. Confirmei as aplicações em 14/11/2026 e complementei o relato de P03 com a mudança de data e o reagendamento. A responsabilidade pela conferência do material é minha.

Em 22/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para trocar o revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar no histórico de versões; os revisores foram indicados por Henrique Schneider. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, João Vitor usou o ChatGPT (OpenAI) para publicar o link da apresentação individual.
