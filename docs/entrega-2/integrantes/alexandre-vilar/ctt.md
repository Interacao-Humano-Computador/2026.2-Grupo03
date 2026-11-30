# CTT – Alexandre Vilar

## Tabela de contribuição

**Tabela 1 – Contribuições na página CTT – Alexandre Vilar**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | Solicitação e definição do recorte da atualização | [Artefato](ctt.md) | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | — | — | — |
| Henrique Schneider Fernandes da Rosa | Criação da página que sinaliza a pendência, para organizar o site | [CTT – Alexandre Vilar](ctt.md) | — |
| João Vitor Tavares de Sá Lima | — | — | — |

Fonte: elaborado pelo autor (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões da página CTT – Alexandre Vilar**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 30/11/2026 | 1.0 | Criação da página que sinaliza o artefato individual ainda não publicado | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.1 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |
| 30/11/2026 | 1.2 | Modelo CTT da vistoria | Alexandre Vilar (solicitante) | [VERIFICAR: revisor] |

Fonte: elaborado pelo autor (2026).

## 1. Introdução

Este modelo CTT complementa o [HTA](hta.md) com a ordem e as alternativas do agendamento. A Figura 1 apresenta os operadores de relação temporal.

??? quote "Figura 1 – Operadores do CTT"
    ![Operadores do CTT](../../../assets/fontes/bs-cap06-slide-26-ctt-relacoes.jpg)

    Fonte: material de apoio do capítulo 6 de Barbosa e Silva (2010).

## 2. Modelo do agendamento

A Tabela 3 mostra os ramos de escolha e a passagem de dados entre tarefas. Os operadores `[]`, `>>` e `[]>>` representam escolha, habilitação e habilitação com passagem de informação.

**Tabela 3 – Relações entre tarefas da vistoria**

| Tarefa composta | Relação entre subtarefas | Executor |
| --- | --- | --- |
| Abrir serviço | Agendamento presencial `>>` Atendimento presencial `>>` Novo agendamento | Usuário e interface |
| Definir atendimento | Selecionar Vistoria de Transferência Veicular `[]>>` escolher Lago Sul `[]>>` consultar datas | Usuário e interface |
| Escolher vaga | Data com vaga `[]>>` consultar horários. Data sem vaga `[]>>` procurar outra data. | Usuário e interface |
| Lidar com horário indisponível | Escolher outro horário na data `[]` voltar ao calendário | Usuário |
| Concluir | Selecionar vaga `[]>>` Concluir `[]>>` exibir confirmação `>>` conferir resumo | Usuário e interface |

Fonte: [cenário da vistoria](cenarios.md) e [fluxo do Figma](../../../entrega-7/integrantes/alexandre-vilar/prototipo.md#versao).

A consulta de datas e horários se repete até haver uma opção disponível ou a pessoa encerrar a tentativa. A confirmação usa a seleção de serviço, unidade, data e horário.

## Referências

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Interação Humano-Computador*. Rio de Janeiro: Elsevier, 2010.

SALES, André Barros de. *Plano de Ensino*: Interação Humano Computador (FGA0173), 02/2026, Turma 01, v1. Brasília: Universidade de Brasília, 2026.

## Agradecimentos e uso de IA generativa

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para criar esta página de pendência a partir das páginas publicadas. Nenhum conteúdo do artefato foi produzido. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, a pedido de Alexandre Vilar, o ChatGPT apoiou a organização e a redação desta versão usando os materiais do projeto. A revisão humana está pendente.
