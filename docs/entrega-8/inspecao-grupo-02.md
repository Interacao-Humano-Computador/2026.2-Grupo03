# Inspeção do Grupo 02

## Tabela de contribuição

**Tabela 1 – Contribuição no artefato Inspeção do Grupo 02**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | Elaboração das fichas de inspeção (Lista de Inspeção G02) | [Lista de Inspeção G02](https://docs.google.com/document/d/1gcXUOK05QTGt55CzKkkouvXiDb9zyD0r0_EK7fr35UY/edit) | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | — | — | — |
| Henrique Schneider Fernandes da Rosa | Preparação da inspeção (passo 3 de Fagan): download das páginas e dos PDFs e registro preliminar das avaliações | [Inspeção do Grupo 02](inspecao-grupo-02.md) | — |
| João Vitor Tavares de Sá Lima | — | — | — |

Fonte: elaborado pelos autores (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do artefato Inspeção do Grupo 02**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 23/11/2026 | 0.1 | Reestruturação da página: a inspeção passa a usar as 314 fichas da Lista de Inspeção G02 (Alexandre Vilar), por entrega, no mesmo formato da inspeção do próprio grupo | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | João Vitor |
| 30/11/2026 | 0.2 | Chamada no texto das tabelas e figuras | Henrique Schneider Fernandes da Rosa | João Vitor (revisão pendente) |

Fonte: elaborado pelos autores (2026).

## 1. Introdução

Esta página registra a inspeção dos artefatos do projeto do Grupo 02 (NoFluxoUnB, [site](https://interacao-humano-computador.github.io/2026.2-Grupo02/index.html)) pelo Grupo 03, na Entrega 8. A inspeção segue o método de Fagan e a lista de inspeção descrita na [página do material conceitual](inspecao-fagan/index.md), com o mesmo formato adotado na inspeção do [próprio grupo](inspecao-grupo-03.md) e na do [Grupo 05](inspecao-grupo-05.md). O planejamento era fazer a inspeção dos grupos +1 e −1 na mesma reunião da inspeção do próprio grupo, mas o tamanho da lista de verificação não permitiu, e cada grupo ficou com a sua página.

As fichas vêm da Lista de Inspeção G02, elaborada por Alexandre Vilar com apoio do ChatGPT (OpenAI), em [documento do Google Docs](https://docs.google.com/document/d/1gcXUOK05QTGt55CzKkkouvXiDb9zyD0r0_EK7fr35UY/edit). Cada ficha avalia uma página, um PDF, um modelo individualizado ou um recurso externo, com os itens G1 a G8 e P1 a P8 do Plano de Ensino (Sales, 2026) e, quando cabível, itens técnicos C. O relatório da inspeção do Grupo 02 (versão 1.1, de 23/11/2026) reúne as mesmas fichas e foi entregue em arquivo Word.

## 2. Escopo

A lista usa a versão do código-fonte do site consultada em 22/11/2026 e cobre 240 arquivos HTML e PDF, 36 modelos individualizados dentro de páginas (nove perfis, oito personas, oito cenários e onze análises de tarefas), 36 recursos externos vinculados (vídeos e o arquivo Figma) e duas fichas de requisitos do conjunto, num total de 314 fichas. Os vídeos e o arquivo Figma foram catalogados, mas não assistidos nem executados; os PDFs foram lidos por extração de texto. A página da [Entrega 8](inspecao-grupo-02/entrega-8.md) traz a verificação automática do artefato da própria Entrega 8.

A Tabela 3 mostra as fichas do Grupo 02 e as avaliações de cada conjunto.

**Tabela 3 – Fichas do Grupo 02 e avaliações por conjunto**

| Conjunto | Fichas | Conforme | Não conforme | A confirmar | Não se aplica |
| --- | :---: | :---: | :---: | :---: | :---: |
| [Entrega 1](inspecao-grupo-02/entrega-1.md) | 16 | 57 | 57 | 61 | 103 |
| [Entrega 2](inspecao-grupo-02/entrega-2.md) | 66 | 446 | 144 | 211 | 401 |
| [Entrega 3](inspecao-grupo-02/entrega-3.md) | 20 | 114 | 65 | 77 | 99 |
| [Entrega 4](inspecao-grupo-02/entrega-4.md) | 47 | 220 | 185 | 183 | 243 |
| [Entrega 5](inspecao-grupo-02/entrega-5.md) | 28 | 150 | 89 | 115 | 147 |
| [Entrega 6](inspecao-grupo-02/entrega-6.md) | 37 | 149 | 159 | 155 | 187 |
| [Entrega 7](inspecao-grupo-02/entrega-7.md) | 24 | 103 | 99 | 97 | 128 |
| [Itens gerais do projeto](inspecao-grupo-02/projeto.md) | 76 | 145 | 92 | 227 | 860 |
| **Total** | **314** | **1384** | **890** | **1126** | **2168** |

Fonte: elaborado pelos autores (2026), a partir da Lista de Inspeção G02. As contagens são ocorrências de itens, e não defeitos únicos: uma mesma pendência pode reaparecer no documento hospedeiro, nos seus modelos e numa cópia em PDF.

## 3. Resultado da preparação

A verificação é documental e assistida por IA: ela confere se o elemento existe, mas não se o conteúdo está certo, e fica sujeita à reunião de inspeção (passo 4). “A confirmar” não equivale a “Não conforme”. Os achados que a lista indica para discussão primeiro são:

- Revisão nominal da versão atual: várias páginas conservam “A definir (validação pendente)” como revisor. A ficha registra esse dado sem trocar o nome por alguém que ainda não revisou. No relato de Matheus da Entrega 7, o cabeçalho identifica a mesma pessoa como autor e validador; isso não identifica uma revisão independente. O autor precisa indicar quem revisou a versão efetiva, depois da revisão.
- Fotos das referências: há listas nas Entregas 2, 3 e 7 sem imagens de trechos bibliográficos no HTML. A presença de citação ou link para um PDF não demonstra a foto exigida para cada resposta. Nas listas com imagens, a contagem sozinha também não comprova a cobertura item a item. As fichas P2 distinguem a ausência localizada da necessidade de conferir as imagens disponíveis.
- DECIDE: o planejamento do protótipo de papel de Felipe, na Entrega 5, reúne práticas e ética em I e utiliza o segundo D para decidir a análise. A sugestão é preservar os seis sentidos: D objetivos; E perguntas; C métodos; I práticas; D questões éticas; E avaliar, interpretar e apresentar os dados. O conteúdo existente pode ser reorganizado sem inventar outra atividade.
- Piloto da alta fidelidade de Matheus: o relato informa um piloto “sem participante”. Isso documenta uma calibração técnica, mas não demonstra um ensaio da sessão com uma pessoa alheia ao planejamento, conforme a orientação do livro. O achado foi registrado separadamente dos resultados da avaliação, sem incluir dados do piloto na amostra (BARBOSA; SILVA, 2010, pp. 307–308).
- Completude das medidas: o relato de Felipe da Entrega 7 informa que os dados vieram de anotações automáticas ainda não conferidas com os vídeos. Há tempo e satisfação sem registro. No relato de Matheus, há medidas disponíveis para apenas um dos dois participantes. A correção deve partir de registros existentes; onde o dado não puder ser recuperado, a limitação precisa permanecer e o denominador das análises deve refletir os dados válidos.
- Base empírica do perfil administrativo: o acervo identifica a persona Helena e TAR-11 como adições sem pesquisa com administradores. Os modelos podem funcionar como hipóteses de design, mas não devem ser apresentados como necessidades comprovadas desse público. Esse problema afeta a ligação entre coleta, persona, cenário e tarefa, e não apenas uma frase isolada.
- Participação e projeto final: a equipe histórica tem sete nomes, enquanto a Entrega 7 concentra três autores. Isso não prova falta de participação nem permite inferir automaticamente o elenco ativo. A confirmação depende das contribuições efetivas por período. A síntese final também precisa ser confrontada ao instrumento oficial; sua ausência antes do prazo não foi classificada como atraso.

As avaliações de cada ficha estão nas páginas de cada entrega:

- [Inspeção da Entrega 1](inspecao-grupo-02/entrega-1.md) – Planejamento do Projeto
- [Inspeção da Entrega 2](inspecao-grupo-02/entrega-2.md) – Perfil do Usuário, Personas e Análise de Tarefas
- [Inspeção da Entrega 3](inspecao-grupo-02/entrega-3.md) – Princípios Gerais de Projeto, Metas de Usabilidade e Guia de Estilo
- [Inspeção da Entrega 4](inspecao-grupo-02/entrega-4.md) – Planejamento da Avaliação do Storyboard e da Análise de Tarefas
- [Inspeção da Entrega 5](inspecao-grupo-02/entrega-5.md) – Relato dos Resultados do Storyboard e da Análise de Tarefas e Planejamento do Protótipo de Papel
- [Inspeção da Entrega 6](inspecao-grupo-02/entrega-6.md) – Relato dos Resultados da Avaliação do Protótipo de Baixa Fidelidade e Planejamento do de Alta Fidelidade
- [Inspeção da Entrega 7](inspecao-grupo-02/entrega-7.md) – Relato dos Resultados da Avaliação do Protótipo de Alta Fidelidade
- [Inspeção da Entrega 8](inspecao-grupo-02/entrega-8.md) – Verificação dos Artefatos (inspeção do próprio grupo)
- [Inspeção dos itens gerais do projeto](inspecao-grupo-02/projeto.md)

## 4. Pontos para a reunião de inspeção

- **Revisão:** várias páginas conservam “A definir (validação pendente)” como revisor, e a revisão efetiva precisa ser indicada pelo autor.
- **Equipe:** a situação de Rafael Barbosa de Melo e de Tiago Sousa Nepomuceno deve ser confirmada, para que a participação de todos seja avaliada.
- **Vídeos:** não foi conferido se estão como “não listados” no YouTube nem a apresentação pelo próprio autor.
- **Links quebrados:** sete links do menu da inspeção da Entrega 4 levam a páginas inexistentes.

## 5. Encaminhamentos

Esta inspeção registra os defeitos; a correção cabe ao Grupo 02 (passo 5 de Fagan) e a conferência é o passo 6. A reunião de inspeção do Grupo 02, com gravação, ainda será registrada nesta página.

## Referências

SALES, André Barros de. *Plano de Ensino: Interação Humano Computador (FGA0173), 02/2026, Turma 01, v1*. Brasília: Universidade de Brasília, 2026.

SERRANO, Milene; SERRANO, Maurício. *Requisitos*: aula 23: análise, verificação e validação. Brasília: Universidade de Brasília, [20--]. 52 slides.

## Agradecimentos e uso de IA generativa

**Uso de IA generativa nesta página.** Em 23/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi utilizado para organizar as fichas da Lista de Inspeção G02, de Alexandre Vilar, nesta página, sem alterar o conteúdo das avaliações. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para incluir no texto a chamada das tabelas e figuras que não eram citadas, a partir das legendas, a partir dos itens D4 e D5 da verificação da Entrega 8, sem alterar o restante do conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).
