# Verificação dos Artefatos – Entrega 8

## Tabela de contribuição

**Tabela 1 – Contribuição no artefato Verificação dos Artefatos**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | — | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | — | — | — |
| Henrique Schneider Fernandes da Rosa | Verificação automática das páginas do site e organização desta página | [Verificação dos artefatos](verificacao-dos-artefatos.md) | — |
| João Vitor Tavares de Sá Lima | Confirmação das revisões atribuídas a João Vitor e atualização da matriz automática | [Registro](#5-matriz-por-pagina) | — |

Fonte: elaborado pelos autores (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do artefato Verificação dos Artefatos**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 10/11/2026 | 0.1 | Criação da página com os prazos, o método e a matriz de conformidade das páginas do site, gerada por verificação automática de presença de seções, legendas e marcadores | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 15/11/2026 | 0.2 | Atualização da matriz depois da padronização das páginas (seção de IA, referências, contribuição e histórico), da troca dos revisores e da retirada dos marcadores de verificação | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 22/11/2026 | 0.3 | Troca do revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar no histórico de versões; sinalização dos ex-integrantes na tabela de contribuição | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 30/11/2026 | 0.4 | Atualização da matriz com a execução de 30/11/2026, depois das correções dos itens D4 e D5; o script passou a exigir a chamada no texto e a contar revisão pendente como não conforme | Henrique Schneider Fernandes da Rosa | João Vitor |
| 30/11/2026 | 0.5 | Atualização da matriz automática após confirmação das revisões atribuídas a João Vitor | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |

Fonte: elaborado pelos autores (2026).

## 1. Introdução

A Entrega 8 é a “Verificação dos artefatos” (Sales, 2026, Cronograma das Aulas, p. 4): a inspeção de todos os artefatos do projeto do grupo. Esta página antecipa a parte que pode ser feita por leitura automática das páginas do site, a matriz de conformidade com os itens do desenvolvimento do projeto (D1 a D11), e deixa claro o que ainda exige verificação humana. Ela não substitui a inspeção do grupo nem a do Grupo +1.

## 2. Prazos

A Tabela 3 mostra os prazos.

**Tabela 3 – Prazos da Entrega 8 e do Projeto Final**

| Marco | Data | Fonte |
| --- | --- | --- |
| Entrega da Verificação dos Artefatos | 22/11/2026, 23:59 (`VerificaçãodosArtefatosNomedoSite.pdf`) | Sales (2026, p. 4); transcrição das atividades do Moodle |
| Inspeção do Grupo +1 | 23/11/2026 (`VerificaçãodosArtefatosNomedoSiteGrupo+1.pdf`) | Sales (2026, p. 4); transcrição das atividades do Moodle |
| Apresentação da etapa 8 | 24/11/2026 | Sales (2026, p. 5) |
| Entrega do Projeto Final | 30/11/2026, 23:58 (`ProjetoFinalNomedoSite.pdf`) | Sales (2026, p. 6); transcrição das atividades do Moodle |
| Avaliação do Projeto Final | 01/12, 03/12 e 08/12/2026 | Sales (2026, p. 6) |

Fonte: elaborado pelos autores (2026).

## 3. Método

O script [`ferramentas/auditoria-site/auditoria.py`](https://github.com/Interacao-Humano-Computador/2026.2-Grupo03/blob/main/ferramentas/auditoria-site/auditoria.py) lê cada página de `docs/` e confere, para os itens abaixo, se o elemento está presente. Os resultados usam as respostas da disciplina: **Conforme** (C), **Não conforme** (NC) e **Não se aplica** (NA).

O Quadro 1 detalha cada item e o que ainda depende de uma pessoa.

**Quadro 1 – Itens verificados por leitura automática**

| Código | Item (Sales, 2026, pp. 8–9) | Como o script verifica | O que ainda exige conferência humana |
| :---: | --- | --- | --- |
| D1 | Histórico de versão padronizado | Existe a seção “Histórico de versões” | Se a versão mais recente corresponde ao estado da página |
| D2 | Autor(es) e revisor(es) para cada artefato | O revisor da última linha do histórico é nominal, diferente do autor e sem “-”, “—”, “A definir” ou “revisão pendente” | Se o revisor revisou de fato |
| D3 | Referências em todos os artefatos | Existe a seção “Referências” | Formato NBR 6023 e se todas as obras citadas constam |
| D4 | Tabelas e imagens com legenda, fonte e chamada | Cada tabela e imagem tem legenda e fonte, e o texto cita cada uma (as Tabelas 1 e 2, de contribuição e histórico, ficam fora da chamada) | Se a fonte está correta e se a chamada ajuda a leitura |
| D5 | Introdução dos artefatos | Existe a seção “Introdução” | Qualidade do texto |
| D10 | Tabela de contribuição no início | Existe a seção “Tabela de contribuição” | Se todos os integrantes constam, com links |
| D11 | Uso de IA generativa declarado | Existe a seção “Agradecimentos e uso de IA generativa” | Se a declaração diz o que foi feito |

Fonte: elaborado pelos autores (2026), com os itens de Sales (2026, pp. 8–9).

Os itens D6 a D9 (cronograma executado, atas, gravação da reunião e vídeos “não listados”) e os itens de conteúdo de cada entrega não podem ser verificados por leitura automática e dependem da inspeção humana.

## 4. Resultado da verificação automática

A Tabela 4 compara a execução de 15/11/2026 com as duas consultas de 30/11/2026. A última inclui as revisões confirmadas por João Vitor.

**Tabela 4 – Páginas conformes por item antes e depois da confirmação das revisões**

| Item | 15/11/2026 | 30/11/2026 · consulta inicial | 30/11/2026 · após confirmação |
| --- | ---: | ---: | ---: |
| D1 Histórico de versão | 178 de 179 | 297 de 298 | 306 de 307 |
| D2 Autor e revisor nominal | 177 de 179 | 46 de 298 | 163 de 307 |
| D3 Referências | 177 de 179 | 297 de 298 | 306 de 307 |
| D4 Legenda, fonte e chamada das tabelas e imagens | 111 de 179 | 298 de 298 | 306 de 307 |
| D5 Introdução | 134 de 179 | 298 de 298 | 307 de 307 |
| D10 Tabela de contribuição | 178 de 179 | 297 de 298 | 306 de 307 |
| D11 Uso de IA generativa | 178 de 179 | 298 de 298 | 307 de 307 |

Fonte: elaborado pelos autores (2026), com `ferramentas/auditoria-site/auditoria.py`.

A consulta de 15/11 usava critérios diferentes dos adotados em 30/11. Em 30/11/2026, o script passou a exigir a chamada no texto no item D4 e a contar o campo “(revisão pendente)” como não conforme no item D2, e o site passou de 179 para 298 páginas avaliadas. As páginas “Não se aplica” são a página inicial e o modelo de ata. O D4 e o D5 foram corrigidos em 30/11/2026. Na primeira consulta de 30/11, o D2 incluía as versões que aguardavam confirmação. Na última consulta, foram considerados os históricos atualizados após a confirmação de João Vitor. As atribuições ainda pendentes estão em [Revisão por integrante](https://github.com/Interacao-Humano-Computador/2026.2-Grupo03/blob/develop/pendencias/revisao-por-integrante.md).

## 5. Matriz por página

Os Quadros 2 a 10 trazem a matriz da última consulta, um por entrega e um para as páginas gerais. As siglas são C (Conforme), NC (Não conforme) e NA (Não se aplica).
### Entrega 1

**Quadro 2 – Matriz de conformidade das páginas (Entrega 1; C = Conforme, NC = Não conforme, NA = Não se aplica)**

| Página | D1 Histórico | D2 Revisor nominal | D3 Referências | D4 Legenda, fonte e chamada | D5 Introdução | D10 Contribuição | D11 IA |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [entrega-1/integrantes/alexandre-vilar/exercicio-planejamento-avaliacao.md](../entrega-1/integrantes/alexandre-vilar/exercicio-planejamento-avaliacao.md) | C | NC | C | NC | C | C | C |
| [entrega-1/integrantes/alexandre-vilar/exercicio-swebok.md](../entrega-1/integrantes/alexandre-vilar/exercicio-swebok.md) | C | C | C | C | C | C | C |
| [entrega-1/integrantes/alexandre-vilar/exercicio-verificacao-validacao.md](../entrega-1/integrantes/alexandre-vilar/exercicio-verificacao-validacao.md) | C | C | C | C | C | C | C |
| [entrega-1/integrantes/alexandre-vilar/index.md](../entrega-1/integrantes/alexandre-vilar/index.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/alexandre-vilar/lista-decide.md](../entrega-1/integrantes/alexandre-vilar/lista-decide.md) | C | C | C | C | C | C | C |
| [entrega-1/integrantes/alexandre-vilar/lista-metodos-avaliacao.md](../entrega-1/integrantes/alexandre-vilar/lista-metodos-avaliacao.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/gabriel-robson/index.md](../entrega-1/integrantes/gabriel-robson/index.md) | C | C | C | C | C | C | C |
| [entrega-1/integrantes/henrique-schneider/exercicio-planejamento-avaliacao.md](../entrega-1/integrantes/henrique-schneider/exercicio-planejamento-avaliacao.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/henrique-schneider/exercicio-swebok.md](../entrega-1/integrantes/henrique-schneider/exercicio-swebok.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/henrique-schneider/exercicio-verificacao-validacao.md](../entrega-1/integrantes/henrique-schneider/exercicio-verificacao-validacao.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/henrique-schneider/index.md](../entrega-1/integrantes/henrique-schneider/index.md) | C | C | C | C | C | C | C |
| [entrega-1/integrantes/henrique-schneider/lista-decide.md](../entrega-1/integrantes/henrique-schneider/lista-decide.md) | C | C | C | C | C | C | C |
| [entrega-1/integrantes/henrique-schneider/lista-metodos-avaliacao.md](../entrega-1/integrantes/henrique-schneider/lista-metodos-avaliacao.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/joao-vitor/exercicio-planejamento-avaliacao.md](../entrega-1/integrantes/joao-vitor/exercicio-planejamento-avaliacao.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/joao-vitor/exercicio-swebok.md](../entrega-1/integrantes/joao-vitor/exercicio-swebok.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/joao-vitor/exercicio-verificacao-validacao.md](../entrega-1/integrantes/joao-vitor/exercicio-verificacao-validacao.md) | C | C | C | C | C | C | C |
| [entrega-1/integrantes/joao-vitor/index.md](../entrega-1/integrantes/joao-vitor/index.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/joao-vitor/lista-decide.md](../entrega-1/integrantes/joao-vitor/lista-decide.md) | C | NC | C | C | C | C | C |
| [entrega-1/integrantes/joao-vitor/lista-metodos-avaliacao.md](../entrega-1/integrantes/joao-vitor/lista-metodos-avaliacao.md) | C | C | C | C | C | C | C |
| [entrega-1/planejamento/cronograma-executado.md](../entrega-1/planejamento/cronograma-executado.md) | C | C | C | C | C | C | C |
| [entrega-1/planejamento/cronograma-planejado.md](../entrega-1/planejamento/cronograma-planejado.md) | C | NC | C | C | C | C | C |
| [entrega-1/planejamento/ferramentas.md](../entrega-1/planejamento/ferramentas.md) | C | NC | C | C | C | C | C |
| [entrega-1/planejamento/heatmap.md](../entrega-1/planejamento/heatmap.md) | C | C | C | C | C | C | C |
| [entrega-1/planejamento/processo-de-design.md](../entrega-1/planejamento/processo-de-design.md) | C | C | C | C | C | C | C |
| [entrega-1/planejamento/site-escolhido.md](../entrega-1/planejamento/site-escolhido.md) | C | NC | C | C | C | C | C |
| [entrega-1/planejamento/sites-avaliados.md](../entrega-1/planejamento/sites-avaliados.md) | C | C | C | C | C | C | C |
| [entrega-1/relatorio.md](../entrega-1/relatorio.md) | C | C | C | C | C | C | C |
| [entrega-1/verificacao/avaliacao-monitoria.md](../entrega-1/verificacao/avaliacao-monitoria.md) | C | C | C | C | C | C | C |
| [entrega-1/verificacao/inspecao-grupo-03.md](../entrega-1/verificacao/inspecao-grupo-03.md) | C | NC | C | C | C | C | C |
| [entrega-1/verificacao/inspecao-grupo-05.md](../entrega-1/verificacao/inspecao-grupo-05.md) | C | C | C | C | C | C | C |
| [entrega-1/verificacao/listas.md](../entrega-1/verificacao/listas.md) | C | C | C | C | C | C | C |

Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-site/auditoria.py.

### Entrega 2

**Quadro 3 – Matriz de conformidade das páginas (Entrega 2; C = Conforme, NC = Não conforme, NA = Não se aplica)**

| Página | D1 Histórico | D2 Revisor nominal | D3 Referências | D4 Legenda, fonte e chamada | D5 Introdução | D10 Contribuição | D11 IA |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [entrega-2/contribuicoes.md](../entrega-2/contribuicoes.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/aspectos-eticos.md](../entrega-2/integrantes/alexandre-vilar/aspectos-eticos.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/cenarios.md](../entrega-2/integrantes/alexandre-vilar/cenarios.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/ctt.md](../entrega-2/integrantes/alexandre-vilar/ctt.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/hta.md](../entrega-2/integrantes/alexandre-vilar/hta.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/index.md](../entrega-2/integrantes/alexandre-vilar/index.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/lista-ctt.md](../entrega-2/integrantes/alexandre-vilar/lista-ctt.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/lista-elenco-personas.md](../entrega-2/integrantes/alexandre-vilar/lista-elenco-personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/lista-hta.md](../entrega-2/integrantes/alexandre-vilar/lista-hta.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/lista-perfil-usuario.md](../entrega-2/integrantes/alexandre-vilar/lista-perfil-usuario.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/lista-personas.md](../entrega-2/integrantes/alexandre-vilar/lista-personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/perfil-usuario.md](../entrega-2/integrantes/alexandre-vilar/perfil-usuario.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/alexandre-vilar/personas.md](../entrega-2/integrantes/alexandre-vilar/personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/gabriel-robson/index.md](../entrega-2/integrantes/gabriel-robson/index.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/gabriel-robson/lista-elenco-personas.md](../entrega-2/integrantes/gabriel-robson/lista-elenco-personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/gabriel-robson/lista-hta.md](../entrega-2/integrantes/gabriel-robson/lista-hta.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/gabriel-robson/lista-personas.md](../entrega-2/integrantes/gabriel-robson/lista-personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/aspectos-eticos.md](../entrega-2/integrantes/henrique-schneider/aspectos-eticos.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/cenarios.md](../entrega-2/integrantes/henrique-schneider/cenarios.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/ctt.md](../entrega-2/integrantes/henrique-schneider/ctt.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/goms.md](../entrega-2/integrantes/henrique-schneider/goms.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/hta.md](../entrega-2/integrantes/henrique-schneider/hta.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/index.md](../entrega-2/integrantes/henrique-schneider/index.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/lista-ctt.md](../entrega-2/integrantes/henrique-schneider/lista-ctt.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/lista-elenco-personas.md](../entrega-2/integrantes/henrique-schneider/lista-elenco-personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/lista-hta.md](../entrega-2/integrantes/henrique-schneider/lista-hta.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/lista-perfil-usuario.md](../entrega-2/integrantes/henrique-schneider/lista-perfil-usuario.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/lista-personas.md](../entrega-2/integrantes/henrique-schneider/lista-personas.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/perfil-usuario.md](../entrega-2/integrantes/henrique-schneider/perfil-usuario.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/henrique-schneider/personas.md](../entrega-2/integrantes/henrique-schneider/personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/aspectos-eticos.md](../entrega-2/integrantes/joao-vitor/aspectos-eticos.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/cenarios.md](../entrega-2/integrantes/joao-vitor/cenarios.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/ctt.md](../entrega-2/integrantes/joao-vitor/ctt.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/hta.md](../entrega-2/integrantes/joao-vitor/hta.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/index.md](../entrega-2/integrantes/joao-vitor/index.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/lista-ctt.md](../entrega-2/integrantes/joao-vitor/lista-ctt.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/lista-elenco-personas.md](../entrega-2/integrantes/joao-vitor/lista-elenco-personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/lista-hta.md](../entrega-2/integrantes/joao-vitor/lista-hta.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/lista-perfil-usuario.md](../entrega-2/integrantes/joao-vitor/lista-perfil-usuario.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/lista-personas.md](../entrega-2/integrantes/joao-vitor/lista-personas.md) | C | C | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/perfil-usuario.md](../entrega-2/integrantes/joao-vitor/perfil-usuario.md) | C | NC | C | C | C | C | C |
| [entrega-2/integrantes/joao-vitor/personas.md](../entrega-2/integrantes/joao-vitor/personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/perfil-e-tarefas/analise-de-tarefas.md](../entrega-2/perfil-e-tarefas/analise-de-tarefas.md) | C | C | C | C | C | C | C |
| [entrega-2/perfil-e-tarefas/aspectos-eticos-tcle.md](../entrega-2/perfil-e-tarefas/aspectos-eticos-tcle.md) | C | NC | C | C | C | C | C |
| [entrega-2/perfil-e-tarefas/cenarios.md](../entrega-2/perfil-e-tarefas/cenarios.md) | C | NC | C | C | C | C | C |
| [entrega-2/perfil-e-tarefas/perfis-e-personas.md](../entrega-2/perfil-e-tarefas/perfis-e-personas.md) | C | NC | C | C | C | C | C |
| [entrega-2/perfil-e-tarefas/questionarios.md](../entrega-2/perfil-e-tarefas/questionarios.md) | C | NC | C | C | C | C | C |
| [entrega-2/relatorio.md](../entrega-2/relatorio.md) | C | C | C | C | C | C | C |
| [entrega-2/verificacao/avaliacao-monitoria.md](../entrega-2/verificacao/avaliacao-monitoria.md) | C | C | C | C | C | C | C |
| [entrega-2/verificacao/inspecao-grupo-02.md](../entrega-2/verificacao/inspecao-grupo-02.md) | C | NC | C | C | C | C | C |
| [entrega-2/verificacao/inspecao-grupo-03.md](../entrega-2/verificacao/inspecao-grupo-03.md) | C | C | C | C | C | C | C |
| [entrega-2/verificacao/listas.md](../entrega-2/verificacao/listas.md) | C | NC | C | C | C | C | C |

Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-site/auditoria.py.

### Entrega 3

**Quadro 4 – Matriz de conformidade das páginas (Entrega 3; C = Conforme, NC = Não conforme, NA = Não se aplica)**

| Página | D1 Histórico | D2 Revisor nominal | D3 Referências | D4 Legenda, fonte e chamada | D5 Introdução | D10 Contribuição | D11 IA |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [entrega-3/contribuicoes.md](../entrega-3/contribuicoes.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/alexandre-vilar/caracteristicas-da-plataforma.md](../entrega-3/integrantes/alexandre-vilar/caracteristicas-da-plataforma.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/alexandre-vilar/guia-de-estilo.md](../entrega-3/integrantes/alexandre-vilar/guia-de-estilo.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/alexandre-vilar/index.md](../entrega-3/integrantes/alexandre-vilar/index.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/alexandre-vilar/metas-de-usabilidade.md](../entrega-3/integrantes/alexandre-vilar/metas-de-usabilidade.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/alexandre-vilar/principios-gerais.md](../entrega-3/integrantes/alexandre-vilar/principios-gerais.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/gabriel-robson/index.md](../entrega-3/integrantes/gabriel-robson/index.md) | C | C | C | C | C | C | C |
| [entrega-3/integrantes/henrique-schneider/caracteristicas-da-plataforma.md](../entrega-3/integrantes/henrique-schneider/caracteristicas-da-plataforma.md) | C | C | C | C | C | C | C |
| [entrega-3/integrantes/henrique-schneider/guia-de-estilo.md](../entrega-3/integrantes/henrique-schneider/guia-de-estilo.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/henrique-schneider/index.md](../entrega-3/integrantes/henrique-schneider/index.md) | C | C | C | C | C | C | C |
| [entrega-3/integrantes/henrique-schneider/metas-de-usabilidade.md](../entrega-3/integrantes/henrique-schneider/metas-de-usabilidade.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/henrique-schneider/principios-gerais.md](../entrega-3/integrantes/henrique-schneider/principios-gerais.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/joao-vitor/caracteristicas-da-plataforma.md](../entrega-3/integrantes/joao-vitor/caracteristicas-da-plataforma.md) | C | C | C | C | C | C | C |
| [entrega-3/integrantes/joao-vitor/guia-de-estilo.md](../entrega-3/integrantes/joao-vitor/guia-de-estilo.md) | C | C | C | C | C | C | C |
| [entrega-3/integrantes/joao-vitor/index.md](../entrega-3/integrantes/joao-vitor/index.md) | C | NC | C | C | C | C | C |
| [entrega-3/integrantes/joao-vitor/metas-de-usabilidade.md](../entrega-3/integrantes/joao-vitor/metas-de-usabilidade.md) | C | C | C | C | C | C | C |
| [entrega-3/integrantes/joao-vitor/principios-gerais.md](../entrega-3/integrantes/joao-vitor/principios-gerais.md) | C | NC | C | C | C | C | C |
| [entrega-3/principios-metas-e-guia/guia-de-estilo.md](../entrega-3/principios-metas-e-guia/guia-de-estilo.md) | C | NC | C | C | C | C | C |
| [entrega-3/principios-metas-e-guia/metas-de-usabilidade.md](../entrega-3/principios-metas-e-guia/metas-de-usabilidade.md) | C | C | C | C | C | C | C |
| [entrega-3/principios-metas-e-guia/principios-gerais.md](../entrega-3/principios-metas-e-guia/principios-gerais.md) | C | C | C | C | C | C | C |
| [entrega-3/relatorio.md](../entrega-3/relatorio.md) | C | C | C | C | C | C | C |
| [entrega-3/verificacao/avaliacao-monitoria.md](../entrega-3/verificacao/avaliacao-monitoria.md) | C | C | C | C | C | C | C |
| [entrega-3/verificacao/inspecao-grupo-03.md](../entrega-3/verificacao/inspecao-grupo-03.md) | C | NC | C | C | C | C | C |
| [entrega-3/verificacao/inspecao-grupo-07.md](../entrega-3/verificacao/inspecao-grupo-07.md) | C | C | C | C | C | C | C |
| [entrega-3/verificacao/listas.md](../entrega-3/verificacao/listas.md) | C | NC | C | C | C | C | C |

Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-site/auditoria.py.

### Entrega 4

**Quadro 5 – Matriz de conformidade das páginas (Entrega 4; C = Conforme, NC = Não conforme, NA = Não se aplica)**

| Página | D1 Histórico | D2 Revisor nominal | D3 Referências | D4 Legenda, fonte e chamada | D5 Introdução | D10 Contribuição | D11 IA |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [entrega-4/contribuicoes.md](../entrega-4/contribuicoes.md) | C | NC | C | C | C | C | C |
| [entrega-4/integrantes/alexandre-vilar/index.md](../entrega-4/integrantes/alexandre-vilar/index.md) | C | C | C | C | C | C | C |
| [entrega-4/integrantes/alexandre-vilar/lista-storyboard.md](../entrega-4/integrantes/alexandre-vilar/lista-storyboard.md) | C | NC | C | C | C | C | C |
| [entrega-4/integrantes/alexandre-vilar/planejamento-individual.md](../entrega-4/integrantes/alexandre-vilar/planejamento-individual.md) | C | C | C | C | C | C | C |
| [entrega-4/integrantes/gabriel-robson/index.md](../entrega-4/integrantes/gabriel-robson/index.md) | C | C | C | C | C | C | C |
| [entrega-4/integrantes/gabriel-robson/planejamento-individual.md](../entrega-4/integrantes/gabriel-robson/planejamento-individual.md) | C | C | C | C | C | C | C |
| [entrega-4/integrantes/henrique-schneider/index.md](../entrega-4/integrantes/henrique-schneider/index.md) | C | NC | C | C | C | C | C |
| [entrega-4/integrantes/henrique-schneider/lista-storyboard.md](../entrega-4/integrantes/henrique-schneider/lista-storyboard.md) | C | C | C | C | C | C | C |
| [entrega-4/integrantes/henrique-schneider/planejamento-individual.md](../entrega-4/integrantes/henrique-schneider/planejamento-individual.md) | C | C | C | C | C | C | C |
| [entrega-4/integrantes/joao-vitor/index.md](../entrega-4/integrantes/joao-vitor/index.md) | C | NC | C | C | C | C | C |
| [entrega-4/integrantes/joao-vitor/lista-storyboard.md](../entrega-4/integrantes/joao-vitor/lista-storyboard.md) | C | C | C | C | C | C | C |
| [entrega-4/integrantes/joao-vitor/planejamento-individual.md](../entrega-4/integrantes/joao-vitor/planejamento-individual.md) | C | C | C | C | C | C | C |
| [entrega-4/planejamento-da-avaliacao/decide.md](../entrega-4/planejamento-da-avaliacao/decide.md) | C | C | C | C | C | C | C |
| [entrega-4/relatorio.md](../entrega-4/relatorio.md) | C | C | C | C | C | C | C |
| [entrega-4/verificacao/inspecao-grupo-01.md](../entrega-4/verificacao/inspecao-grupo-01.md) | C | NC | C | C | C | C | C |
| [entrega-4/verificacao/inspecao-grupo-03.md](../entrega-4/verificacao/inspecao-grupo-03.md) | C | C | C | C | C | C | C |
| [entrega-4/verificacao/listas.md](../entrega-4/verificacao/listas.md) | C | NC | C | C | C | C | C |

Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-site/auditoria.py.

### Entrega 5

**Quadro 6 – Matriz de conformidade das páginas (Entrega 5; C = Conforme, NC = Não conforme, NA = Não se aplica)**

| Página | D1 Histórico | D2 Revisor nominal | D3 Referências | D4 Legenda, fonte e chamada | D5 Introdução | D10 Contribuição | D11 IA |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [entrega-5/contribuicoes.md](../entrega-5/contribuicoes.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/alexandre-vilar/avaliacao.md](../entrega-5/integrantes/alexandre-vilar/avaliacao.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/alexandre-vilar/hta-atual.md](../entrega-5/integrantes/alexandre-vilar/hta-atual.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/alexandre-vilar/hta-redesign.md](../entrega-5/integrantes/alexandre-vilar/hta-redesign.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/alexandre-vilar/index.md](../entrega-5/integrantes/alexandre-vilar/index.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/alexandre-vilar/prototipo-papel.md](../entrega-5/integrantes/alexandre-vilar/prototipo-papel.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/alexandre-vilar/relatorio-pos-entrevista.md](../entrega-5/integrantes/alexandre-vilar/relatorio-pos-entrevista.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/alexandre-vilar/roteiro-entrevista.md](../entrega-5/integrantes/alexandre-vilar/roteiro-entrevista.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/alexandre-vilar/storyboard.md](../entrega-5/integrantes/alexandre-vilar/storyboard.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/alexandre-vilar/video-entrevista.md](../entrega-5/integrantes/alexandre-vilar/video-entrevista.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/gabriel-robson/avaliacao.md](../entrega-5/integrantes/gabriel-robson/avaliacao.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/gabriel-robson/hta-atual.md](../entrega-5/integrantes/gabriel-robson/hta-atual.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/gabriel-robson/hta-redesign.md](../entrega-5/integrantes/gabriel-robson/hta-redesign.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/gabriel-robson/index.md](../entrega-5/integrantes/gabriel-robson/index.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/gabriel-robson/roteiro-entrevista.md](../entrega-5/integrantes/gabriel-robson/roteiro-entrevista.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/gabriel-robson/storyboard.md](../entrega-5/integrantes/gabriel-robson/storyboard.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/henrique-schneider/avaliacao.md](../entrega-5/integrantes/henrique-schneider/avaliacao.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/henrique-schneider/hta-atual.md](../entrega-5/integrantes/henrique-schneider/hta-atual.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/henrique-schneider/hta.md](../entrega-5/integrantes/henrique-schneider/hta.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/henrique-schneider/index.md](../entrega-5/integrantes/henrique-schneider/index.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/henrique-schneider/prototipo-papel.md](../entrega-5/integrantes/henrique-schneider/prototipo-papel.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/henrique-schneider/relatorio-pos-entrevista.md](../entrega-5/integrantes/henrique-schneider/relatorio-pos-entrevista.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/henrique-schneider/roteiro-entrevista.md](../entrega-5/integrantes/henrique-schneider/roteiro-entrevista.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/henrique-schneider/storyboard.md](../entrega-5/integrantes/henrique-schneider/storyboard.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/henrique-schneider/video-entrevista.md](../entrega-5/integrantes/henrique-schneider/video-entrevista.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/joao-vitor/avaliacao.md](../entrega-5/integrantes/joao-vitor/avaliacao.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/joao-vitor/hta-atual.md](../entrega-5/integrantes/joao-vitor/hta-atual.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/joao-vitor/hta-redesign.md](../entrega-5/integrantes/joao-vitor/hta-redesign.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/joao-vitor/index.md](../entrega-5/integrantes/joao-vitor/index.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/joao-vitor/prototipo-papel.md](../entrega-5/integrantes/joao-vitor/prototipo-papel.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/joao-vitor/relatorio-pos-entrevista.md](../entrega-5/integrantes/joao-vitor/relatorio-pos-entrevista.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/joao-vitor/roteiro-entrevista.md](../entrega-5/integrantes/joao-vitor/roteiro-entrevista.md) | C | C | C | C | C | C | C |
| [entrega-5/integrantes/joao-vitor/storyboard.md](../entrega-5/integrantes/joao-vitor/storyboard.md) | C | NC | C | C | C | C | C |
| [entrega-5/integrantes/joao-vitor/video-entrevista.md](../entrega-5/integrantes/joao-vitor/video-entrevista.md) | C | NC | C | C | C | C | C |
| [entrega-5/relatorio-do-grupo.md](../entrega-5/relatorio-do-grupo.md) | C | NC | C | C | C | C | C |
| [entrega-5/relatorio.md](../entrega-5/relatorio.md) | C | C | C | C | C | C | C |
| [entrega-5/verificacao/inspecao-grupo-03.md](../entrega-5/verificacao/inspecao-grupo-03.md) | C | NC | C | C | C | C | C |
| [entrega-5/verificacao/inspecao-grupo-08.md](../entrega-5/verificacao/inspecao-grupo-08.md) | C | NC | C | C | C | C | C |
| [entrega-5/verificacao/lista-de-verificacao.md](../entrega-5/verificacao/lista-de-verificacao.md) | C | NC | C | C | C | C | C |

Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-site/auditoria.py.

### Entrega 6

**Quadro 7 – Matriz de conformidade das páginas (Entrega 6; C = Conforme, NC = Não conforme, NA = Não se aplica)**

| Página | D1 Histórico | D2 Revisor nominal | D3 Referências | D4 Legenda, fonte e chamada | D5 Introdução | D10 Contribuição | D11 IA |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [entrega-6/contribuicoes.md](../entrega-6/contribuicoes.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/alexandre-vilar/especificacao-alta-fidelidade.md](../entrega-6/integrantes/alexandre-vilar/especificacao-alta-fidelidade.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/alexandre-vilar/index.md](../entrega-6/integrantes/alexandre-vilar/index.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/alexandre-vilar/planejamento-alta-fidelidade.md](../entrega-6/integrantes/alexandre-vilar/planejamento-alta-fidelidade.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/alexandre-vilar/planejamento-papel.md](../entrega-6/integrantes/alexandre-vilar/planejamento-papel.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/alexandre-vilar/prototipo-papel.md](../entrega-6/integrantes/alexandre-vilar/prototipo-papel.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/alexandre-vilar/verificacao.md](../entrega-6/integrantes/alexandre-vilar/verificacao.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/alexandre-vilar/video-avaliacao.md](../entrega-6/integrantes/alexandre-vilar/video-avaliacao.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/gabriel-robson/imagens/LEIA-ME-legendas.md](../entrega-6/integrantes/gabriel-robson/imagens/LEIA-ME-legendas.md) | NC | NC | NC | C | C | NC | C |
| [entrega-6/integrantes/gabriel-robson/index.md](../entrega-6/integrantes/gabriel-robson/index.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/gabriel-robson/planejamento-alta-fidelidade.md](../entrega-6/integrantes/gabriel-robson/planejamento-alta-fidelidade.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/gabriel-robson/prototipo-papel.md](../entrega-6/integrantes/gabriel-robson/prototipo-papel.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/gabriel-robson/video-avaliacao.md](../entrega-6/integrantes/gabriel-robson/video-avaliacao.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/henrique-schneider/especificacao-alta-fidelidade.md](../entrega-6/integrantes/henrique-schneider/especificacao-alta-fidelidade.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/henrique-schneider/index.md](../entrega-6/integrantes/henrique-schneider/index.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/henrique-schneider/planejamento-alta-fidelidade.md](../entrega-6/integrantes/henrique-schneider/planejamento-alta-fidelidade.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/henrique-schneider/planejamento-papel.md](../entrega-6/integrantes/henrique-schneider/planejamento-papel.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/henrique-schneider/prototipo-papel.md](../entrega-6/integrantes/henrique-schneider/prototipo-papel.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/henrique-schneider/verificacao.md](../entrega-6/integrantes/henrique-schneider/verificacao.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/henrique-schneider/video-avaliacao.md](../entrega-6/integrantes/henrique-schneider/video-avaliacao.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/joao-vitor/especificacao-alta-fidelidade.md](../entrega-6/integrantes/joao-vitor/especificacao-alta-fidelidade.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/joao-vitor/index.md](../entrega-6/integrantes/joao-vitor/index.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/joao-vitor/planejamento-alta-fidelidade.md](../entrega-6/integrantes/joao-vitor/planejamento-alta-fidelidade.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/joao-vitor/planejamento-papel.md](../entrega-6/integrantes/joao-vitor/planejamento-papel.md) | C | C | C | C | C | C | C |
| [entrega-6/integrantes/joao-vitor/prototipo-papel.md](../entrega-6/integrantes/joao-vitor/prototipo-papel.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/joao-vitor/verificacao.md](../entrega-6/integrantes/joao-vitor/verificacao.md) | C | NC | C | C | C | C | C |
| [entrega-6/integrantes/joao-vitor/video-avaliacao.md](../entrega-6/integrantes/joao-vitor/video-avaliacao.md) | C | NC | C | C | C | C | C |
| [entrega-6/relatorio.md](../entrega-6/relatorio.md) | C | C | C | C | C | C | C |
| [entrega-6/verificacao/inspecao-grupo-03.md](../entrega-6/verificacao/inspecao-grupo-03.md) | C | C | C | C | C | C | C |
| [entrega-6/verificacao/inspecao-grupo-08.md](../entrega-6/verificacao/inspecao-grupo-08.md) | C | C | C | C | C | C | C |
| [entrega-6/verificacao/lista-de-verificacao.md](../entrega-6/verificacao/lista-de-verificacao.md) | C | NC | C | C | C | C | C |

Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-site/auditoria.py.

### Entrega 7

**Quadro 8 – Matriz de conformidade das páginas (Entrega 7; C = Conforme, NC = Não conforme, NA = Não se aplica)**

| Página | D1 Histórico | D2 Revisor nominal | D3 Referências | D4 Legenda, fonte e chamada | D5 Introdução | D10 Contribuição | D11 IA |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [entrega-7/integrantes/alexandre-vilar/index.md](../entrega-7/integrantes/alexandre-vilar/index.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/alexandre-vilar/planejamento.md](../entrega-7/integrantes/alexandre-vilar/planejamento.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/alexandre-vilar/prototipo.md](../entrega-7/integrantes/alexandre-vilar/prototipo.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/alexandre-vilar/relato.md](../entrega-7/integrantes/alexandre-vilar/relato.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/alexandre-vilar/roteiro-apresentacao.md](../entrega-7/integrantes/alexandre-vilar/roteiro-apresentacao.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/alexandre-vilar/roteiro.md](../entrega-7/integrantes/alexandre-vilar/roteiro.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/alexandre-vilar/transcricoes.md](../entrega-7/integrantes/alexandre-vilar/transcricoes.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/alexandre-vilar/verificacao.md](../entrega-7/integrantes/alexandre-vilar/verificacao.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/index.md](../entrega-7/integrantes/henrique-schneider/index.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/piloto.md](../entrega-7/integrantes/henrique-schneider/piloto.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/planejamento.md](../entrega-7/integrantes/henrique-schneider/planejamento.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/prototipo.md](../entrega-7/integrantes/henrique-schneider/prototipo.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/relato.md](../entrega-7/integrantes/henrique-schneider/relato.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/roteiro-apresentacao.md](../entrega-7/integrantes/henrique-schneider/roteiro-apresentacao.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/roteiro.md](../entrega-7/integrantes/henrique-schneider/roteiro.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/sessao-p8.md](../entrega-7/integrantes/henrique-schneider/sessao-p8.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/transcricao-p8.md](../entrega-7/integrantes/henrique-schneider/transcricao-p8.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/transcricao-piloto.md](../entrega-7/integrantes/henrique-schneider/transcricao-piloto.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/transcricoes.md](../entrega-7/integrantes/henrique-schneider/transcricoes.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/henrique-schneider/verificacao.md](../entrega-7/integrantes/henrique-schneider/verificacao.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/joao-vitor/index.md](../entrega-7/integrantes/joao-vitor/index.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/joao-vitor/planejamento.md](../entrega-7/integrantes/joao-vitor/planejamento.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/joao-vitor/prototipo.md](../entrega-7/integrantes/joao-vitor/prototipo.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/joao-vitor/relato.md](../entrega-7/integrantes/joao-vitor/relato.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/joao-vitor/roteiro-apresentacao.md](../entrega-7/integrantes/joao-vitor/roteiro-apresentacao.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/joao-vitor/roteiro.md](../entrega-7/integrantes/joao-vitor/roteiro.md) | C | C | C | C | C | C | C |
| [entrega-7/integrantes/joao-vitor/transcricoes.md](../entrega-7/integrantes/joao-vitor/transcricoes.md) | C | NC | C | C | C | C | C |
| [entrega-7/integrantes/joao-vitor/verificacao.md](../entrega-7/integrantes/joao-vitor/verificacao.md) | C | C | C | C | C | C | C |
| [entrega-7/relatorio.md](../entrega-7/relatorio.md) | C | C | C | C | C | C | C |
| [entrega-7/verificacao/inspecao-grupo-03.md](../entrega-7/verificacao/inspecao-grupo-03.md) | C | NC | C | C | C | C | C |
| [entrega-7/verificacao/inspecao-grupo-a-confirmar.md](../entrega-7/verificacao/inspecao-grupo-a-confirmar.md) | C | C | C | C | C | C | C |
| [entrega-7/verificacao/lista-de-verificacao.md](../entrega-7/verificacao/lista-de-verificacao.md) | C | C | C | C | C | C | C |

Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-site/auditoria.py.

### Entrega 8

**Quadro 9 – Matriz de conformidade das páginas (Entrega 8; C = Conforme, NC = Não conforme, NA = Não se aplica)**

| Página | D1 Histórico | D2 Revisor nominal | D3 Referências | D4 Legenda, fonte e chamada | D5 Introdução | D10 Contribuição | D11 IA |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [entrega-8/criacao-da-lista.md](../entrega-8/criacao-da-lista.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-fagan/entrega-1.md](../entrega-8/inspecao-fagan/entrega-1.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-fagan/entrega-2.md](../entrega-8/inspecao-fagan/entrega-2.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-fagan/entrega-3.md](../entrega-8/inspecao-fagan/entrega-3.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-fagan/entrega-4.md](../entrega-8/inspecao-fagan/entrega-4.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-fagan/entrega-5.md](../entrega-8/inspecao-fagan/entrega-5.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-fagan/entrega-6.md](../entrega-8/inspecao-fagan/entrega-6.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-fagan/entrega-7.md](../entrega-8/inspecao-fagan/entrega-7.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-fagan/index.md](../entrega-8/inspecao-fagan/index.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-fagan/projeto.md](../entrega-8/inspecao-fagan/projeto.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02.md](../entrega-8/inspecao-grupo-02.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02/entrega-1.md](../entrega-8/inspecao-grupo-02/entrega-1.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02/entrega-2.md](../entrega-8/inspecao-grupo-02/entrega-2.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02/entrega-3.md](../entrega-8/inspecao-grupo-02/entrega-3.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02/entrega-4.md](../entrega-8/inspecao-grupo-02/entrega-4.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02/entrega-5.md](../entrega-8/inspecao-grupo-02/entrega-5.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02/entrega-6.md](../entrega-8/inspecao-grupo-02/entrega-6.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02/entrega-7.md](../entrega-8/inspecao-grupo-02/entrega-7.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02/entrega-8.md](../entrega-8/inspecao-grupo-02/entrega-8.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-grupo-02/projeto.md](../entrega-8/inspecao-grupo-02/projeto.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-grupo-03.md](../entrega-8/inspecao-grupo-03.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-grupo-05.md](../entrega-8/inspecao-grupo-05.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-grupo-05/entrega-1.md](../entrega-8/inspecao-grupo-05/entrega-1.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-grupo-05/entrega-2.md](../entrega-8/inspecao-grupo-05/entrega-2.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-grupo-05/entrega-3.md](../entrega-8/inspecao-grupo-05/entrega-3.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-grupo-05/entrega-8.md](../entrega-8/inspecao-grupo-05/entrega-8.md) | C | C | C | C | C | C | C |
| [entrega-8/inspecao-grupo-05/entregas-4-a-7.md](../entrega-8/inspecao-grupo-05/entregas-4-a-7.md) | C | NC | C | C | C | C | C |
| [entrega-8/inspecao-grupo-05/projeto.md](../entrega-8/inspecao-grupo-05/projeto.md) | C | C | C | C | C | C | C |
| [entrega-8/integrantes/alexandre-vilar/artefatos-inspecionados.md](../entrega-8/integrantes/alexandre-vilar/artefatos-inspecionados.md) | C | NC | C | C | C | C | C |
| [entrega-8/integrantes/alexandre-vilar/index.md](../entrega-8/integrantes/alexandre-vilar/index.md) | C | NC | C | C | C | C | C |
| [entrega-8/integrantes/alexandre-vilar/participacao.md](../entrega-8/integrantes/alexandre-vilar/participacao.md) | C | C | C | C | C | C | C |
| [entrega-8/integrantes/alexandre-vilar/verificacao-individual.md](../entrega-8/integrantes/alexandre-vilar/verificacao-individual.md) | C | NC | C | C | C | C | C |
| [entrega-8/integrantes/henrique-schneider/artefatos-inspecionados.md](../entrega-8/integrantes/henrique-schneider/artefatos-inspecionados.md) | C | C | C | C | C | C | C |
| [entrega-8/integrantes/henrique-schneider/index.md](../entrega-8/integrantes/henrique-schneider/index.md) | C | NC | C | C | C | C | C |
| [entrega-8/integrantes/henrique-schneider/participacao.md](../entrega-8/integrantes/henrique-schneider/participacao.md) | C | C | C | C | C | C | C |
| [entrega-8/integrantes/henrique-schneider/verificacao-individual.md](../entrega-8/integrantes/henrique-schneider/verificacao-individual.md) | C | NC | C | C | C | C | C |
| [entrega-8/integrantes/joao-vitor/artefatos-inspecionados.md](../entrega-8/integrantes/joao-vitor/artefatos-inspecionados.md) | C | NC | C | C | C | C | C |
| [entrega-8/integrantes/joao-vitor/index.md](../entrega-8/integrantes/joao-vitor/index.md) | C | NC | C | C | C | C | C |
| [entrega-8/integrantes/joao-vitor/participacao.md](../entrega-8/integrantes/joao-vitor/participacao.md) | C | C | C | C | C | C | C |
| [entrega-8/integrantes/joao-vitor/verificacao-individual.md](../entrega-8/integrantes/joao-vitor/verificacao-individual.md) | C | NC | C | C | C | C | C |
| [entrega-8/relatorio.md](../entrega-8/relatorio.md) | C | C | C | C | C | C | C |
| [entrega-8/verificacao-dos-artefatos.md](../entrega-8/verificacao-dos-artefatos.md) | C | NC | C | C | C | C | C |
| [entrega-8/verificacao-final/entrega-1.md](../entrega-8/verificacao-final/entrega-1.md) | C | NC | C | C | C | C | C |
| [entrega-8/verificacao-final/entrega-2.md](../entrega-8/verificacao-final/entrega-2.md) | C | C | C | C | C | C | C |
| [entrega-8/verificacao-final/entrega-3.md](../entrega-8/verificacao-final/entrega-3.md) | C | C | C | C | C | C | C |
| [entrega-8/verificacao-final/entrega-4.md](../entrega-8/verificacao-final/entrega-4.md) | C | C | C | C | C | C | C |
| [entrega-8/verificacao-final/entrega-5.md](../entrega-8/verificacao-final/entrega-5.md) | C | C | C | C | C | C | C |
| [entrega-8/verificacao-final/entrega-6.md](../entrega-8/verificacao-final/entrega-6.md) | C | C | C | C | C | C | C |
| [entrega-8/verificacao-final/entrega-7.md](../entrega-8/verificacao-final/entrega-7.md) | C | C | C | C | C | C | C |
| [entrega-8/verificacao-final/entrega-8.md](../entrega-8/verificacao-final/entrega-8.md) | C | C | C | C | C | C | C |
| [entrega-8/verificacao-final/index.md](../entrega-8/verificacao-final/index.md) | C | C | C | C | C | C | C |
| [entrega-8/verificacao-final/projeto.md](../entrega-8/verificacao-final/projeto.md) | C | NC | C | C | C | C | C |

Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-site/auditoria.py.

### Páginas gerais

**Quadro 10 – Matriz de conformidade das páginas (Páginas gerais; C = Conforme, NC = Não conforme, NA = Não se aplica)**

| Página | D1 Histórico | D2 Revisor nominal | D3 Referências | D4 Legenda, fonte e chamada | D5 Introdução | D10 Contribuição | D11 IA |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [apresentacoes.md](../apresentacoes.md) | C | NC | C | C | C | C | C |
| [atas/ata-reuniao-20260927-01.md](../atas/ata-reuniao-20260927-01.md) | C | NC | C | C | C | C | C |
| [atas/ata-reuniao-20261014-02.md](../atas/ata-reuniao-20261014-02.md) | C | C | C | C | C | C | C |
| [atas/index.md](../atas/index.md) | C | C | C | C | C | C | C |
| [atas/modelo.md](../atas/modelo.md) | NA | NA | NA | NA | NA | NA | NA |
| [disciplina/plano-de-ensino.md](../disciplina/plano-de-ensino.md) | C | C | C | C | C | C | C |
| [index.md](../index.md) | NA | NA | NA | NA | NA | NA | NA |
| [indice.md](../indice.md) | C | NC | C | C | C | C | C |
| [integrantes/alexandre-vilar.md](../integrantes/alexandre-vilar.md) | C | C | C | C | C | C | C |
| [integrantes/eduardo-ribeiro.md](../integrantes/eduardo-ribeiro.md) | C | C | C | C | C | C | C |
| [integrantes/gabriel-robson.md](../integrantes/gabriel-robson.md) | C | C | C | C | C | C | C |
| [integrantes/henrique-schneider.md](../integrantes/henrique-schneider.md) | C | C | C | C | C | C | C |
| [integrantes/index.md](../integrantes/index.md) | C | NC | C | C | C | C | C |
| [integrantes/joao-vitor.md](../integrantes/joao-vitor.md) | C | C | C | C | C | C | C |
| [listas-verificacao/autoavaliacao.md](../listas-verificacao/autoavaliacao.md) | C | C | C | C | C | C | C |
| [listas-verificacao/grupo-01.md](../listas-verificacao/grupo-01.md) | C | NC | C | C | C | C | C |
| [listas-verificacao/grupo-02.md](../listas-verificacao/grupo-02.md) | C | C | C | C | C | C | C |
| [listas-verificacao/grupo-05.md](../listas-verificacao/grupo-05.md) | C | NC | C | C | C | C | C |
| [listas-verificacao/grupo-07.md](../listas-verificacao/grupo-07.md) | C | NC | C | C | C | C | C |
| [listas-verificacao/grupo-08.md](../listas-verificacao/grupo-08.md) | C | NC | C | C | C | C | C |
| [listas-verificacao/grupos-pendentes.md](../listas-verificacao/grupos-pendentes.md) | C | C | C | C | C | C | C |
| [listas-verificacao/index.md](../listas-verificacao/index.md) | C | NC | C | C | C | C | C |
| [listas-verificacao/projeto-final.md](../listas-verificacao/projeto-final.md) | C | C | C | C | C | C | C |
| [relatorios/index.md](../relatorios/index.md) | C | C | C | C | C | C | C |
| [trabalhos-avaliativos/alexandre-vilar.md](../trabalhos-avaliativos/alexandre-vilar.md) | C | NC | C | C | C | C | C |
| [trabalhos-avaliativos/gabriel-robson.md](../trabalhos-avaliativos/gabriel-robson.md) | C | C | C | C | C | C | C |
| [trabalhos-avaliativos/henrique-schneider.md](../trabalhos-avaliativos/henrique-schneider.md) | C | C | C | C | C | C | C |
| [trabalhos-avaliativos/index.md](../trabalhos-avaliativos/index.md) | C | NC | C | C | C | C | C |
| [trabalhos-avaliativos/joao-vitor.md](../trabalhos-avaliativos/joao-vitor.md) | C | C | C | C | C | C | C |
| [videos-tempos.md](../videos-tempos.md) | C | NC | C | C | C | C | C |

Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-site/auditoria.py.

## 6. Pendências humanas

As pendências que não podem ser resolvidas por leitura automática (revisores, vídeos, atas, dados das avaliações, lacunas que estavam marcadas nas páginas e decisões do grupo) estão registradas na pasta `pendencias/` do repositório e no [relatório da refatoração](https://github.com/Interacao-Humano-Computador/2026.2-Grupo03/blob/main/REFATORACAO-RELATORIO.md). Os marcadores de verificação que estavam nas páginas foram retirados em 15/11/2026, e o texto de cada um está em `pendencias/marcadores-verificar-removidos.md`.

## Referências

SALES, André Barros de. *Plano de Ensino: Interação Humano Computador (FGA0173), 02/2026, Turma 01, v1*. Brasília: Universidade de Brasília, 2026.

## Agradecimentos e uso de IA generativa

**Uso de IA generativa nesta página.** Em 10/11/2026, o Claude (Anthropic) foi utilizado, a pedido de Henrique Schneider, para escrever o script de verificação automática, executá-lo sobre as páginas do site e organizar esta página com o resultado. A matriz mostra apenas a presença de seções, legendas e marcadores e não avalia a qualidade do conteúdo. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (Sales, 2026, p. 3).

Em 22/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para trocar o revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar no histórico de versões e sinalizar os ex-integrantes na tabela de contribuição; os revisores foram indicados por Henrique Schneider. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para ajustar o script de verificação (chamada no texto, blocos recolhíveis e revisão pendente), executá-lo de novo e atualizar a matriz desta página. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, João Vitor utilizou o ChatGPT (OpenAI) para executar a auditoria automática, preservar os resultados anteriores da Tabela 4 e atualizar a matriz com a saída do script.
