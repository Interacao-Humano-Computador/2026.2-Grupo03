# Modelo de Ata de Reunião

## Tabela de contribuição

**Tabela 1 – Contribuições no artefato Modelo de Ata de Reunião**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | Nenhuma até esta versão | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | Nenhuma até esta versão | — | — |
| Henrique Schneider Fernandes da Rosa | Criação do modelo de ata (versões 1.0 e 1.1) | [Modelo](#2-modelo) | — |
| João Vitor Tavares de Sá Lima | Nenhuma até esta versão | — | — |

Fonte: elaborado pelos autores (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do Modelo de Ata de Reunião**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 15/10/2026 | 1.0 | Criação do modelo a partir do modelo de ata do MCTIC, dos itens 7 a 9 do desenvolvimento do projeto do Plano de Ensino e da lista aplicada pela monitoria na Entrega 2 | Henrique Schneider | Alexandre Vilar |
| 17/10/2026 | 1.1 | Organização por entrega: equipe atual na tabela de contribuição do modelo e orientação para campos sem informação | Henrique Schneider | Alexandre Vilar |
| 10/11/2026 | 1.2 | Substituição do revisor genérico ou vazio por Gabriel Robson no histórico de versões | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 22/11/2026 | 1.3 | Troca do revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar no histórico de versões; sinalização dos ex-integrantes na tabela de contribuição | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 30/11/2026 | 1.4 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |

Fonte: elaborado pelos autores (2026).

## Introdução

Este modelo junta o que a disciplina pede de uma ata (Quadro 1 da [página de atas](index.md)) numa página Markdown pronta para copiar. As seções 1 a 6 são as do modelo de ata do MCTIC (MCTI, [20--]). O objetivo e as atividades definidas vêm do item 7 do desenvolvimento do projeto (SALES, 2026, p. 9), e a gravação, do item 8 (SALES, 2026, p. 9) e da lista da monitoria, que pede a câmera aberta (SILVA, 2026, p. 1).

O modelo do MCTIC prevê telefone, e-mail e assinatura de cada convocado. Esses campos foram retirados porque o site é público e não deve expor dados pessoais dos integrantes.

## 1. Como usar

1. Crie o arquivo `docs/atas/ata-reuniao-AAAAMMDD-XX.md`, com a data da reunião e o número sequencial da ata.
2. Copie o bloco da seção 2 e substitua cada texto entre colchetes. Campo sem informação recebe "—" ou "Não se aplica", nunca um valor presumido.
3. Os tipos dos assuntos tratados são os do modelo do MCTIC (Quadro 1).
4. Faça os passos da seção 4 da [página de atas](index.md).

**Quadro 1 – Tipos de assunto tratado do modelo do MCTIC**

| Tipo | Significado |
| --- | --- |
| Apresentação | Exposição de um assunto durante a reunião, que não depende de avaliação ou aprovação |
| Decisão | Execução aprovada, sem avaliação posterior e sem impacto em custo e prazo |
| Definição | Causa impacto em prazo e custo, mas a execução já está aprovada pelo solicitante |
| Solicitação | Pode causar impacto; depende de avaliação do responsável, com estudo de viabilidade |
| Pendência | Dúvida não resolvida, que ainda será discutida e depende de outros envolvidos |

Fonte: adaptado de MCTI ([20--], p. 2).

## 2. Modelo

```markdown
# Ata da Reunião XX – DD/MM/AAAA: [título curto da reunião]

## Tabela de contribuição

**Tabela 1 – Contribuições no artefato Ata da Reunião XX**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | [participação, redação ou "Não participou"] | [link] | [link da gravação] |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | [...] | [...] | [...] |
| Henrique Schneider Fernandes da Rosa | [...] | [...] | [...] |
| João Vitor Tavares de Sá Lima | [...] | [...] | [...] |

Fonte: elaborado pelos autores (AAAA).

## Histórico de versões

**Tabela 2 – Histórico de versões da Ata da Reunião XX**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| DD/MM/AAAA | 1.0 | Registro da reunião | [redator] | [revisor que não seja o redator] |

Fonte: elaborado pelos autores (AAAA).

## Introdução

[Uma ou duas frases: o que foi a reunião e por que ela aconteceu.]

## 1. Identificação

A Tabela 3 identifica a reunião.

**Tabela 3 – Identificação da Reunião XX**

| Campo | Registro |
| --- | --- |
| Data | DD/MM/AAAA |
| Início (previsto / realizado) | HH:MM / HH:MM |
| Término (previsto / realizado) | HH:MM / HH:MM |
| Local | [sala ou ferramenta on-line] |
| Redator | [nome] |
| Convocados | [nomes] |
| Presentes | [nomes] |
| Ausentes | [nomes ou "Nenhum"] |
| Gravação | [link do YouTube, "não listado", câmera aberta] |

Fonte: elaborado pelos autores (AAAA).

### Objetivo

[Objetivo da reunião.]

## 2. Pauta

A Tabela 4 traz a pauta da reunião.

**Tabela 4 – Pauta da Reunião XX**

| Nº | Descrição |
| :---: | --- |
| 1 | [assunto] |

Fonte: elaborado pelos autores (AAAA).

## 3. Pendências anteriores

A Tabela 5 registra as pendências anteriores.

**Tabela 5 – Pendências anteriores**

| Nº | Pendência | Responsável | Data |
| :---: | --- | --- | --- |
| 1 | [pendência da ata anterior] | [nome] | DD/MM/AAAA |

Fonte: elaborado pelos autores (AAAA).

## 4. Assuntos tratados

A Tabela 6 resume os assuntos tratados.

**Tabela 6 – Assuntos tratados na Reunião XX**

| Nº | Descrição | Tipo |
| :---: | --- | --- |
| 1 | [mesmo número da pauta; o que foi determinado] | [Apresentação / Decisão / Definição / Solicitação / Pendência] |

Fonte: elaborado pelos autores (AAAA).

## 5. Próxima reunião

[Data, horário e pauta prevista.]

## 6. Compromissos

A Tabela 7 lista os compromissos definidos.

**Tabela 7 – Compromissos definidos na Reunião XX**

| Nº | Compromisso | Responsável | Data |
| :---: | --- | --- | --- |
| 1 | [atividade definida] | [nome] | DD/MM/AAAA |

Fonte: elaborado pelos autores (AAAA).

## Referências

[Referências citadas na ata, em ABNT.]

## Agradecimentos e uso de IA generativa

[Ferramentas de IA usadas na ata, ou "Não foi utilizada IA generativa nesta ata."]
```

Em 10/11/2026 e 15/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para substituir, no histórico de versões, o revisor genérico ou vazio por Gabriel Robson, indicado por Henrique Schneider como revisor, sem alterar o conteúdo da página.

## Referências

MINISTÉRIO DA CIÊNCIA, TECNOLOGIA E INOVAÇÕES. *Exemplo de Ata de Reunião*. Brasília, DF: MCTI, [20--]. Disponível em: https://ps.mctic.gov.br/MCTI-PS/guidances/examples/Ata_Reuniao_35E290FE.html?nodeId=e8d6222d. Acesso em: 15 out. 2026.

SALES, André Barros de. *Plano de Ensino: Interação Humano Computador (FGA0173), 02/2026, Turma 01, v1*. Brasília: Universidade de Brasília, 2026.

SILVA, Giovana Barbosa da. *Atividade avaliativa: IHC: Etapa 2: Grupo 3*. Brasília: Universidade de Brasília, 2026. Avaliação da monitoria, 01 out. 2026. Documento recebido pelo grupo.

## Agradecimentos e uso de IA generativa

**Uso de IA generativa nesta página.** Em 15/10/2026 e 17/10/2026, o Claude (Anthropic) foi utilizado, a pedido de Henrique Schneider, para organizar este modelo a partir do modelo de ata do MCTIC, do Plano de Ensino e da lista da monitoria. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 22/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para trocar o revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar no histórico de versões e sinalizar os ex-integrantes na tabela de contribuição; os revisores foram indicados por Henrique Schneider. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).
