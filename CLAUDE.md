# CLAUDE.md — Grupo 03 (IHC 2026.2 · Detran-DF)

Instruções para qualquer IA que trabalhe neste repositório. A base continua sendo [`Refatoração/CLAUDE.md`](Refatoração/CLAUDE.md) (regras da disciplina, modelo de página, ABNT, histórico de versões). Este arquivo registra o que mudou depois dela e as regras definidas por Henrique Schneider em 29/11/2026. Quando os dois divergirem, vale este arquivo.

## 1. Estado do projeto (30/11/2026)

- **Integrantes atuais:** Alexandre Vilar Valadares Fonsêca (Aluno 01), Henrique Schneider Fernandes da Rosa (Aluno 02) e João Vitor Tavares de Sá Lima (Aluno 03).
- **Ex-integrantes:** Gabriel Robson (Aluno 04, saiu em 22/11/2026), Eduardo Ribeiro (Aluno 05) e Camile Barbosa (Aluno 06). Nas tabelas de contribuição eles aparecem com “(ex-integrante)”.
- **Branches:** o trabalho vai para a `develop`. A `main` publica o site e só recebe merge com pedido explícito. Não abrir PR sem o usuário conferir antes.
- **Commits:** no nome do usuário que pediu, **sem** linha `Co-Authored-By`. Isto substitui a regra 7 de `Refatoração/CLAUDE.md`. O uso de IA continua declarado nas páginas (seção 3).
- **Prazo:** o Projeto Final vence em 30/11/2026 (Plano de Ensino, pp. 4–6).

## 2. Planilha de contribuições

- Planilha no Google: https://docs.google.com/spreadsheets/d/1PPor7f4ewErbJuzRBGBQTuVKfk42pA3PUvflS4BXDm4/edit. Cópia local sem commit: `Planilha_Contribuicoes_Grupo03.xlsx`.
- **Não reimportar o `.xlsx` por cima da planilha do Google.** Na Matriz do Google, os números usam `=LET(...HYPERLINK(...))` sobre a aba Participações; o arquivo local usa `COUNTIFS` com links fixos.
- Novas participações entram na aba Participações, inseridas **antes da última linha**, para as faixas das fórmulas se estenderem.
- Antes de atualizar, rodar `git fetch` e olhar a `main`: integrantes publicam nela direto.
- **Aba Completude** (criada em 29/11/2026): cada artefato individual por integrante, com estado `Feito`, `Parcial` ou `Falta`, link, o que falta e se exige ação direta do integrante. O resumo (K1:O5) e o gráfico atualizam sozinhos. Ao criar ou completar um artefato, atualize a linha correspondente.

## 3. Regras para completar os artefatos (definidas em 29/11/2026)

1. **Todo artefato individual deve existir para todos os integrantes atuais**, cada um na própria pasta `docs/entrega-N/integrantes/<integrante>/`. A aba Completude é a lista de referência.
   - Desde 30/11/2026: **todos** os artefatos da disciplina são feitos por todos os integrantes, de forma repetida, inclusive os que o grupo já publicou como artefato único (perfil, personas, cenários, ética, HTA, CTT, princípios, metas, guia de estilo, plataforma, verificação). Cada um aparece na aba do integrante.
   - As abas dos integrantes usam **os mesmos títulos, na mesma ordem**, em cada entrega (ver o `mkdocs.yml`). Páginas extras ficam em “Anexos”. Artefato que falta de Alexandre ou João Vitor tem uma página de pendência, sem conteúdo escrito no nome deles.
2. **Sinalizar o que falta para cada integrante.** Para Alexandre e João Vitor, apenas sinalizar: não criar material no nome deles. O Plano de Ensino (p. 2) dá nota zero a quem apresenta como de outra pessoa o que ela não fez.
3. **Materiais de Henrique Schneider que faltam, total ou parcialmente, podem ser criados ou completados**, seguindo o livro-texto (Barbosa e Silva, 2010; Barbosa et al., 2021; Preece, Rogers e Sharp), o Plano de Ensino e o Aprender, no modelo de página de `Refatoração/CLAUDE.md`, seção 3.
4. **O que exige o integrante** (gravação, entrevista, sessão com participante, envio no Aprender, apresentação em vídeo) não é inventado: fica sinalizado na página e na aba Completude, com o marcador `**[AÇÃO DO INTEGRANTE: ...]**`.
5. **Prefira formas visuais** quando ajudarem: HTA em diagrama, mapas mentais, fluxos, imagens.
6. **Autoria:** nos materiais criados para um integrante, a coluna Autor(es) do histórico e a tabela de contribuição trazem só o nome do integrante, sem “com apoio do Claude”. A IA não é autora (Código de Conduta da SBC, Plano de Ensino, p. 3).
7. **Declaração de IA obrigatória:** a seção “Agradecimentos e uso de IA generativa” continua em toda página criada ou alterada, dizendo o que foi feito com a ferramenta. O Plano de Ensino (p. 3) exige que o uso “deve ser declarado explicitamente no trabalho”. Não remover nem omitir.
8. **Datas reais:** material criado agora leva a data em que foi criado. Uma lista do Moodle feita depois do prazo não pode ser apresentada como entregue no prazo.
9. **Fontes:** citação com página e foto do trecho do livro, como já fazem as listas de verificação do projeto.
10. Toda mudança relevante é registrada neste arquivo (seção 4).
11. **Itens D4 e D5:** toda página tem introdução, e toda tabela, quadro e figura, inclusive a recolhida em `??? quote`, tem legenda, fonte e chamada no texto (“A Tabela 3 …”, “Trecho na Figura 1.”). As Tabelas 1 e 2 (contribuição e histórico) dispensam a chamada. Conferir com `python ferramentas/auditoria-site/auditoria.py matriz`.

## 4. Registro de mudanças

| Data | Mudança |
| --- | --- |
| 30/11/2026 | Alexandre: proto-persona e cenário de vistoria presencial, HTA individual e do redesign e especificação de alta fidelidade alinhados à versão de referência da Entrega 7. |
| 30/11/2026 | Alexandre: lista de métodos, exercício de planejamento, CTT, quatro artefatos da Entrega 3, roteiro da Entrega 7, índice das gravações e verificação documental individual. Transcrição integral e revisão humana seguem pendentes. |
| 29/11/2026 | Página Apresentações: vídeos que faltavam e participantes corrigidos (commit `9a8990d` na `develop`). |
| 29/11/2026 | Commit `ad83003` de João Vitor (persona e cenário de Carlos) trazido da `main` para a `develop` como `a6a96ca`. |
| 29/11/2026 | Planilha: 10 participações registradas, links da Matriz refeitos por fórmula, abas Documentos e Participações atualizadas com o `ad83003`. |
| 29/11/2026 | Planilha: aba Completude criada, com resumo e gráfico. Criação deste arquivo com as regras da seção 3. |
| 29/11/2026 | Henrique, Entrega 5: Seção 7 da HTA (`hta.md` v1.4) com a HTA do processo atual (diagrama SVG, Tabelas 6 e 7) a partir de https://cnh-df.detran.df.gov.br/ (capturas em `arquivos/fonte-detran-cnh-df-*.png`) e das entrevistas. As telas do Portal de Serviços exigem login: ficou `[AÇÃO DO INTEGRANTE]`. |
| 29/11/2026 | Henrique, Entrega 6: página nova `verificacao.md` (D1–D11 e C1–C11), incluída no `mkdocs.yml` e na Tabela 3 da visão geral. |
| 29/11/2026 | Henrique, Entrega 7: `verificacao.md` v1.2 com a conferência item a item (D1–D11 e C1–C12). Aba Completude atualizada nas linhas 22, 35 e 44. |
| 29/11/2026 | Planilha: aba **Progresso** (segunda aba) com o critério de “completo” de cada aba, a contagem feito/falta (86,3% no total somado, commit `1000e98`) e as pendências por responsável. Só a linha Completude se atualiza sozinha; as outras exigem nova medição depois de cada mudança no site. |
| 30/11/2026 | Henrique, Entrega 2: perfil de usuário, três personas, cenários, aspectos éticos, HTA, CTT e GOMS individuais, com diagramas SVG e fotos das fontes; as três figuras de fonte de Perfis e Personas passaram ao formato recolhível. |
| 30/11/2026 | Henrique, Entrega 3: princípios, metas e guia de estilo individuais; a página de características da plataforma passou para a pasta de Henrique (o redirecionamento antigo aponta para ela). |
| 30/11/2026 | Entregas 5 a 8: HTA do processo atual de Henrique em página própria, avaliação, planejamento e vídeo do papel; separação por integrante na Entrega 8 (artefatos inspecionados, participação e verificação). |
| 30/11/2026 | Henrique: listas de verificação das Entregas 1, 2 e 4 e exercícios de verificação e validação e do SWEBOK (perguntas 5 a 7 pendentes: dependem da versão 3 do guia). Elaborados depois do prazo, com o envio no Aprender marcado como ação do integrante. |
| 30/11/2026 | Menu: títulos iguais por integrante; 35 páginas de pendência de Alexandre e João Vitor. Listas de Verificação separada por grupo inspecionado; lista do Projeto Final só na Entrega 8. |
| 30/11/2026 | Novas páginas `indice.md` (aba Índice) e `videos-tempos.md` (tempos dos 33 vídeos, a partir das legendas automáticas); página inicial refeita com o mapa do site. Índice, mapa e tabela das entregas são gerados a partir do menu: ao mudar o menu, conferir essas duas páginas. |
| 30/11/2026 | Privacidade: números de matrícula de alunos de outro grupo ocultados em três páginas da inspeção do Grupo 02 e em `entrega-8-pdfs/Relatorio_Inspecao_Grupo02.docx`. Eles continuam na `main` publicada até o próximo merge e no histórico do Git. |
| 30/11/2026 | Planilha: Completude com 56 artefatos (11 novos) e Progresso atualizado (Completude 115/168; Documentos e Autoria 108/283, porque falta indicar o revisor das versões de 29 e 30/11/2026). Matriz e Participações aguardam o commit. |
| 30/11/2026 | Planilha: 40 participações de Henrique (commits `1000e98` e `9fcccf0`) lançadas em Participações e contadas na Matriz; campo novo “Análise de Tarefas - CTT”; Progresso atualizado (Matriz 293/354; total 800/1291). As 41 páginas criadas nas pastas de Alexandre e João Vitor não contam como participação. A aba Autoria e revisão ainda não tem as páginas novas. |
| 30/11/2026 | Correção de concordância (“ao”, “à”, “às”) nas oito listas de verificação de Henrique. |
| 30/11/2026 | Fotos das fontes das Entregas 1 a 8 no bloco recolhível (`??? quote`), em 25 páginas; só diagramas de autoria própria ficam abertos. Toda foto de fonte nova entra recolhida. Os dez recortes do roteiro de entrevista de João Vitor não informam obra nem página. |
| 30/11/2026 | Entrega 8: `relatorio.md` (texto do relatório do Google Docs, com o que foi aplicado), `criacao-da-lista.md` (embasamento teórico e processo da lista) e `verificacao-final/` (10 páginas): 100 artefatos; 667 conformes, 14 parciais, 301 não conformes, 57 não se aplica e 35 artefatos ausentes. É preparação de um só autor, em parte automática, e não reunião de inspeção; os itens V1 a V11 foram propostos nela. Os números são um retrato de 30/11 e não se atualizam sozinhos. |
| 30/11/2026 | `pendencias/pendencias-dos-integrantes.md`: vídeos, tarefas marcadas, correções de conteúdo e artefatos ausentes por responsável. |
| 30/11/2026 | Planilha: aba Progresso atualizada sobre a cópia local, sem commit (Documentos e Autoria 102/295; total 788/1315). Participações, Matriz, Documentos e Autoria e revisão das páginas novas aguardam o commit. |
| 30/11/2026 | `pendencias/revisao-por-integrante.md`: as 192 páginas sem revisor foram sorteadas entre Alexandre Vilar e João Vitor. Os campos `[VERIFICAR: revisor]` continuam; o nome só entra depois que a própria pessoa revisar e confirmar. Não preencher revisor por sorteio. |
| 30/11/2026 | A pedido de Henrique Schneider, os 425 campos de revisor das 192 páginas passaram a mostrar o nome sorteado com “(revisão pendente)”. Isso não é revisão feita: conta como não conforme no G2 e no G8. Só retirar “(revisão pendente)” depois que a própria pessoa confirmar; não trocar por nome sem a marcação. Versões novas sem revisor seguem usando `[VERIFICAR: revisor]`. |
| 30/11/2026 | D4 e D5 regularizados: introdução na única página sem ela; 3 legendas criadas e as legendas vazias ou erradas corrigidas; chamadas incluídas no texto para as tabelas e para as figuras recolhidas (181 páginas). A fonte dos dez recortes do roteiro de João Vitor foi completada com a seção, a tabela e a página impressas nas imagens; a obra (Barbosa et al., 2021) foi identificada pela numeração e a página do primeiro recorte, deduzida: João Vitor deve confirmar. As versões novas dessas páginas levam o revisor sorteado com “(revisão pendente)” (substitui, nelas, o `[VERIFICAR: revisor]`); a lista de revisão passou a 252 páginas. |
| 30/11/2026 | `auditoria.py`: D4 passou a exigir a chamada no texto e a reconhecer blocos recolhíveis; D2 conta “revisão pendente” como não conforme. Matriz de `verificacao-dos-artefatos.md` refeita sobre 298 páginas: D4 e D5 298/298; D2 46/298. Verificação final: 686 conformes, 14 parciais, 282 não conformes, 57 não se aplica e 35 artefatos ausentes. Planilha, aba Progresso: Documentos e Autoria 42/295; total 668/1315, sem commit. |
| 30/11/2026 | Planilha: 12 participações de Henrique do commit `2f83688` lançadas em Participações e contadas na Matriz; campo novo “Relatório da entrega” na Etapa 8; Progresso atualizado (Matriz 294/357; total 669/1318). Por decisão de Henrique Schneider, as três linhas de Alexandre Vilar e João Vitor nas tabelas de contribuição do relatório e da criação da lista não foram lançadas na planilha. As abas Documentos e Autoria e revisão ainda não têm as páginas novas. |
| 30/11/2026 | Planilha: 92 páginas novas incluídas em Documentos (situação “só na develop”) e em Autoria e revisão: 51 como “Criou”, 35 como “Sinalizou pendência” e 6 como “Organizou página” (as 41 das pastas de Alexandre Vilar e João Vitor não contam como documento criado). Nenhuma linha “Revisou”: as revisões estão pendentes. Documentos criados de Henrique na Matriz: 121 → 172. As colunas das 208 páginas antigas em Documentos não foram atualizadas. |
| 30/11/2026 | Planilha, aba Documentos: as 208 linhas antigas atualizadas até o commit `2f83688` (160 com versão, revisão, última alteração e número de commits novos; 7 com a seção do menu). A coluna de revisores mantém quem já constava como revisor declarado e acrescenta “revisão pendente” quando a última versão aguarda revisão. |
| 30/11/2026 | Merge da `develop` na `main` (commit `5f5b45b`), pedido por Henrique Schneider. O conflito em `perfis-e-personas.md` foi resolvido com a versão da `develop`, que já continha o commit `ad83003`. Publicação concluída: as 295 páginas do menu respondem no site. Na planilha, a coluna Situação das 92 páginas novas passou a “no ar” e a nota da aba Progresso registra o merge. |
| 30/11/2026 | João Vitor, Entrega 6: especificação de alta fidelidade da biometria (v2.0), elaborada em 30/11 a partir da HTA, do papel e da versão navegável da Entrega 7. Inclui recortes de Preece, Rogers e Sharp e de Barbosa e Silva, diagrama do fluxo, telas, critérios T1–T4 e checklist. A visão geral vincula a especificação. Revisão e registro da sessão definitiva em papel pendentes. A especificação de Alexandre continua sinalizada como ausente. |
| 30/11/2026 | Planilha: participação de João Vitor pela especificação de biometria lançada na aba Participações, contando 1 com link na Matriz E106. Completude marca o documento como feito na develop e sinaliza a revisão e a especificação ainda ausente de Alexandre. A lista de pendências registra a sessão definitiva em papel e a revisão do novo documento. |
| 30/11/2026 | Listas de verificação: três regras definidas por Henrique Schneider (cada integrante com 3 itens; autor em toda questão; fonte com obra, página e foto recolhível). `ferramentas/auditoria-listas/auditoria_listas.py` confere por entrega e o Quadro 5 de `listas-verificacao/index.md` mostra o resultado. Foram criados 43 itens (E1 N1–N9; E2 22–30; E4 N8–N11; E6 C12–C17; E7 C13–C18; E8 F1–F9) com fotos recortadas do livro em `docs/assets/fontes/`; os itens R/N da inspeção do Grupo 08 passaram à lista da Entrega 5. **Exceção à regra 2 da seção 3, a pedido de Henrique Schneider:** itens propostos para Alexandre Vilar e João Vitor levam “(autoria pendente de confirmação)” e o marcador `[AÇÃO DO INTEGRANTE]`; não são trabalho deles até confirmarem. Entrega 2: autor dos itens 13–21 e fonte do 16 seguem `[VERIFICAR]`. |
| 30/11/2026 | Cada entrega ganhou a aba “Inspeção” (Grupo 03 e grupo inspecionado, sem “+1/-1”); novas páginas `inspecao-grupo-03.md` nas Entregas 1 a 7 e páginas de situação para as Entregas 6 (Grupo 08) e 7 (grupo a confirmar). Na Entrega 8, Fagan, Grupo 05 e Grupo 02 ficaram dentro de “Inspeção”. |
| 30/11/2026 | Planilha de João Vitor: registradas as participações nas inspeções do próprio grupo nas Entregas 5 e 6 (Matriz E81 e E102). A especificação de biometria v2.0 (E106) passou a apontar para o Pages publicado e entrou em Documentos e Autoria e revisão. Completude agora aponta para as evidências coletivas de perfil, persona, cenário, TCLE e metas, mantendo as versões individuais como pendentes. |
| 30/11/2026 | João Vitor confirmou as revisões atribuídas ao seu nome (310 marcações em 135 páginas) e os 17 itens propostos para ele nas listas de verificação. As marcas foram retiradas dos registros de João Vitor, e a lista de revisões, o Quadro 5 e a matriz da auditoria automática da Entrega 8 foram atualizados. A página individual de Artefatos Inspecionados mantém o gráfico histórico de Fagan e apresenta uma figura adicional baseada na aba Completude (31 feitos, 8 parciais, 17 faltantes). |
| 30/11/2026 | João Vitor adicionou a conferência gravada da Entrega 2 do Grupo 02, preservando o relatório de outubro, e registrou a inspeção gravada da Entrega 6 do Grupo 08. As duas transcrições são baseadas nos DOCX enviados e têm links por fala. As apresentações individuais das Entregas 6 e 7 entraram no índice de vídeos, nas páginas de João Vitor e no acompanhamento da planilha. |
| 30/11/2026 | A pedido de João Vitor: HTA e CTT de consulta de CFCs com diagramas e fundamentação, guia de estilo de biometria em seis partes, e verificações documentais individuais das Entregas 6 e 8. Os modelos se apoiam na página oficial de credenciados e deixam os controles internos do Portal de Serviços a confirmar. As listas registram as lacunas de evidência e a revisão humana pendente. |
| 30/11/2026 | João Vitor autorizou publicar os cinco documentos na main. O acompanhamento registra quatro artefatos como feitos e a verificação individual da Entrega 8 como parcial até a revisão humana. A Figura 2 e a Tabela 5 da Entrega 8 passam a refletir 37 feitos, 9 parciais, 10 faltantes e 9 que exigem ação direta. |
| 30/11/2026 | Entrega Final: relatório com os 14 tópicos, acessível pelo índice de relatórios. Os itens 6 e 11 remetem à mesma tabela de ferramentas. As dificuldades foram fornecidas por João Vitor, e as facilidades inferidas aguardam confirmação. As gravações sem links e a submissão final ficaram sinalizadas. |

## Histórico de versões

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 29/11/2026 | 1.0 | Criação, com o estado do projeto, a planilha e as regras para completar os artefatos | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.1 | Regra de artefatos repetidos por integrante e títulos iguais nas abas; registro das mudanças de 30/11/2026 | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.2 | Registro do lançamento das participações na planilha | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.3 | Registro das fotos recolhíveis, das páginas novas da Entrega 8 e da lista de pendências | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.4 | Regra dos itens D4 e D5 e registro das correções, do script de auditoria e da planilha | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.5 | Registro das participações do commit `2f83688` na planilha | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.6 | Registro das páginas novas nas abas Documentos e Autoria e revisão | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.7 | Registro da atualização das linhas antigas da aba Documentos | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.8 | Registro do merge na `main` e da publicação do site | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.9 | Registro da especificação de alta fidelidade da biometria de João Vitor | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |
| 30/11/2026 | 1.10 | Registro do lançamento da especificação de João Vitor na planilha e da atualização das pendências | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |
| 30/11/2026 | 1.11 | Registro das regras das listas, dos 43 itens novos e da aba Inspeção | Henrique Schneider | [VERIFICAR: revisor] |
| 30/11/2026 | 1.12 | Registro da atualização das participações e evidências de João Vitor na planilha | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |
| 30/11/2026 | 1.13 | Registro da confirmação das revisões e autorias de João Vitor e da atualização da prévia da Entrega 8 | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |
| 30/11/2026 | 1.14 | Registro das inspeções das Entregas 2 e 6 e dos vídeos individuais das Entregas 6 e 7 | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |
| 30/11/2026 | 1.15 | Documentação dos modelos de CFCs e do guia de biometria e conferência individual das Entregas 6 e 8 | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |
| 30/11/2026 | 1.16 | Registro da publicação e da sincronização do mapa de completude de João Vitor | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |
| 30/11/2026 | 1.17 | Registro do relatório da Entrega Final | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |
| 30/11/2026 | 1.18 | Registro dos acessos à Entrega Final no menu, no índice e no rodapé | João Vitor Tavares de Sá Lima | [VERIFICAR: revisor] |
| 30/11/2026 | 1.19 | Ajustes nas tabelas da Entrega Final solicitados por João Vitor | João Vitor Tavares de Sá Lima | Alexandre Vilar Valadares Fonsêca e Henrique Schneider Fernandes da Rosa |
