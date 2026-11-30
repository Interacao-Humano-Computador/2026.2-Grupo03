# Registro de Perfis de Usuário e Personas

## Tabela de contribuição

**Tabela 1 – Contribuições no artefato Perfis de Usuário e Personas**

| Integrante | Contribuição | Atividade (link) | Gravação (link) |
| --- | --- | --- | --- |
| Alexandre Vilar Valadares Fonsêca | Estruturação e catalogação inicial dos perfis e do elenco de personas (v1.0); inclusão dos cenários (v2.2); revisão das v2.0 e v2.1 | [Commit 749868d](https://github.com/Interacao-Humano-Computador/2026.2-Grupo03/commit/749868d) | [Reunião 01 (27/09/2026)](https://youtu.be/jhhM3LJIpgA) |
| Eduardo Ribeiro Gomes da Silva (ex-integrante) | Revisão da v1.0 | — | — |
| Gabriel Robson Nunes Neiva da Silva (ex-integrante) | Revisão da v2.1 | — | [Reunião 01 (27/09/2026)](https://youtu.be/jhhM3LJIpgA) |
| Henrique Schneider Fernandes da Rosa | Consolidação dos três perfis e personas (v2.0); padronização das citações e comprovação visual (v2.1) | [Commit d53cf07](https://github.com/Interacao-Humano-Computador/2026.2-Grupo03/commit/d53cf07); [commit 530579c](https://github.com/Interacao-Humano-Computador/2026.2-Grupo03/commit/530579c) | [Reunião 01 (27/09/2026)](https://youtu.be/jhhM3LJIpgA) |
| João Vitor Tavares de Sá Lima | Caracterização do agendamento de biometria no perfil Condutor Habilitado, elaboração da proto-persona Carlos e redação do cenário de reagendamento (v2.8) | [Persona](#persona-carlos) e [cenário](#cenario-carlos) | — |

Fonte: elaborado pelos autores (2026).

## Histórico de versões

**Tabela 2 – Histórico de versões do artefato Perfis de Usuário e Personas**

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 17/09/2026 | 1.0 | Estruturação e catalogação inicial dos perfis de usuário e elenco de personas. | Alexandre Vilar | Eduardo Ribeiro |
| 27/09/2026 | 2.0 | Atualização e consolidação com os 3 perfis/personas do estudo (Condutor, Candidato e Agente). | Henrique Schneider | Alexandre Vilar |
| 27/09/2026 | 2.1 | Releitura e refinamento do documento, padronização ABNT de citações e adição das referências de comprovação visual do livro de IHC. | Henrique Schneider | Alexandre Vilar, Alexandre Vilar |
| 06/10/2026 | 2.2 | Inclusão dos cenários em seção própria. | Alexandre Vilar | João Vitor |
| 15/10/2026 | 2.3 | Padronização da estrutura (tabela de contribuição, seções numeradas), correção das páginas citadas após conferência no livro, inclusão das fotos das pp. 135 e 175 como Figuras 1 e 2, substituição do marcador `caminho_imagem…` e inclusão da seção de uso de IA | Henrique Schneider | Alexandre Vilar |
| 17/10/2026 | 2.4 | Inclusão da foto da p. 134 de Barbosa e Silva (2010) como Figura 3 e revisão das citações | Henrique Schneider | Alexandre Vilar |
| 10/11/2026 | 2.5 | Substituição do revisor genérico ou vazio por Gabriel Robson no histórico de versões | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 22/11/2026 | 2.6 | Citação do portal do Detran-DF e da NBR 6023, que estavam só nas referências, a partir da inspeção de Fagan da Entrega 8 | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 22/11/2026 | 2.7 | Troca do revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar e João Vitor no histórico de versões; sinalização dos ex-integrantes na tabela de contribuição | Henrique Schneider (solicitante), com apoio do Claude (IA generativa) | Alexandre Vilar |
| 29/11/2026 | 2.8 | Adição do recorte de biometria ao perfil Condutor Habilitado, da proto-persona Carlos e de seu cenário de reagendamento | João Vitor | — |
| 30/11/2026 | 2.9 | Apresentação das fotos das fontes (Figuras 1 a 3) no formato recolhível usado nas abas dos integrantes | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |
| 30/11/2026 | 2.10 | Indicação do revisor sorteado nos campos que aguardavam revisor, marcado como revisão pendente | Henrique Schneider Fernandes da Rosa | Alexandre Vilar (revisão pendente) |

Fonte: elaborado pelos autores (2026).

## 1. Introdução e Escopo

Este documento apresenta a caracterização dos **Perfis de Usuário** e do elenco de **Personas** desenvolvidos para fundamentar o design de Interação Humano-Computador (IHC) do portal do Detran-DF. A definição desses artefatos assegura que as decisões de projeto atendam aos objetivos reais de cidadãos, candidatos à habilitação e servidores do órgão. O portal analisado é o do Detran-DF (Departamento de Trânsito do Distrito Federal, 2026).

O objetivo deste documento é identificar as categorias de usuários do portal do Detran-DF, descrever suas necessidades e vincular personas representativas a essas categorias. O perfil caracteriza quem utiliza o serviço e com qual finalidade; a persona apresenta um personagem fictício (*proto-persona*) que torna concretos o contexto, os objetivos, as atitudes e as dificuldades de um integrante desse perfil.

O recorte contempla o portal público do Detran-DF e, conceitualmente, sistemas institucionais restritos associados às atividades de agentes do órgão.

### 1.1 Importância no Contexto de IHC

A caracterização do **Perfil do Usuário** e a construção de **Personas** constituem pilares essenciais no Design Centrado no Usuário e no desenvolvimento de sistemas interativos. Na disciplina de Interação Humano-Computador (IHC), compreender quem são os usuários reais e quais são suas reais necessidades é fundamental para orientar todas as etapas do projeto de forma fundamentada e empática.

A adoção desses artefatos traz os seguintes benefícios para o projeto:

* **Evita a concepção guiada por suposições:** Impede que os desenvolvedores e designers projetem a interface baseando-se em suas próprias preferências e opiniões pessoais, assegurando que o sistema atenda aos reais objetivos e limitações do público-alvo.
* **Promove uma atitude centrada no usuário:** Mantém o foco na qualidade de uso e nas características dos usuários (grau de escolaridade, experiência tecnológica, autonomia e contexto de uso) ao longo do ciclo de vida iterativo do desenvolvimento.
* **Orienta as metas de design e requisitos:** Auxilia na identificação, priorização e estruturação das tarefas primárias e secundárias que o produto deve apoiar.
* **Direciona o recrutamento e as avaliações de IHC:** Fornece critérios objetivos para selecionar participantes representativos nas sessões de investigação, testes de usabilidade e avaliações de qualidade de uso.

Segundo a literatura de IHC, projetar para o usuário significa garantir que o sistema se adapte ao modo como as pessoas trabalham e interagem, aumentando a comunicabilidade, reduzindo erros de uso e maximizando a usabilidade e a acessibilidade da solução.

### 1.2 Contextualização e Metodologia de Definição dos Perfis e Personas

A estrutura utiliza os critérios normativos sobre demografia, escolaridade, conhecimento do domínio, objetivos, tarefas, frequência de acesso, experiência tecnológica, grau de autonomia e ambiente físico e tecnológico de acesso. 

As informações pessoais e demográficas não definem sozinhas o perfil de usuário: atuam como suporte para contextualizar a persona vinculada. Os personagens, falas (*quotes*) e frequências de uso apresentados são hipóteses de trabalho. Não foram realizadas entrevistas, questionários ou observações com usuários nesta etapa. As personas enquadram-se como **proto-personas**, e os obstáculos mapeados representam hipóteses a serem validadas empiricamente. Os fluxos descrevem ações esperadas segundo a perspectiva do Design Centrado no Usuário, sem reproduzir telas ou estabelecer requisitos administrativos. O portal oficial foi consultado para contextualizar os serviços oferecidos, e a referência institucional sobre o sistema de infrações complementa o recorte do perfil profissional.

## 2. Fundamentação Teórica dos Atributos do Perfil de Usuário

Segundo a literatura de Interação Humano-Computador, a caracterização do perfil de usuário exige a identificação da sua relação com a tecnologia, do seu conhecimento do domínio e das tarefas que precisará realizar.

> Em geral, um perfil de usuário é caracterizado por dados sobre o próprio usuário, dados sobre sua relação com tecnologia, sobre seu conhecimento do domínio do produto e das tarefas que deverá realizar utilizando o produto (Hackos e Redish, 1998; Courage e Baxter, 2005). (Barbosa; Silva, 2010, cap. 6, seç. 6.1, p. 175).

<!-- Citação conferida na Figura 1 (p. 175) em 15/10/2026. A atribuição anterior "Cap. 5, p. 136 / Cap. 6, p. 175" foi corrigida para a página em que o trecho aparece. -->

A Tabela 3 relaciona cada atributo do perfil à fonte teórica; os trechos do livro estão nas Figuras 1, 2 e 3.

**Tabela 3 – Mapeamento dos atributos do perfil do usuário segundo a literatura de IHC**

| Categoria do Atributo | Descrição no Projeto | Citação / Fonte Teórica | Comprovação visual (foto do livro) |
| :--- | :--- | :--- | :--- |
| **Dados Demográficos** | Faixa etária, sexo, ocupação e status socioeconômico dos cidadãos e condutores do DF. | Barbosa; Silva, 2010, cap. 5, seç. 5.2, p. 134; cap. 6, p. 175. | [Figura 1 (p. 175)](#figura-1); [Figura 3 (p. 134)](#figura-3) |
| **Escolaridade e Alfabetismo** | Grau de instrução, interpretação de regras de trânsito e fluência em textos complexos. | Barbosa; Silva, 2010, cap. 5, seç. 5.2, p. 134. | [Figura 3 (p. 134)](#figura-3) |
| **Conhecimento do Domínio** | Propriedade sobre legislação de trânsito, pontuação da CNH e débitos veiculares. | Barbosa; Silva, 2010, cap. 5, seç. 5.2, p. 135. | [Figura 2 (p. 135)](#figura-2) |
| **Experiência Tecnológica** | Frequência de uso de plataformas digitais e familiaridade com dispositivos móveis/desktops. | Barbosa; Silva, 2010, cap. 5, seç. 5.2, p. 134; cap. 6, p. 175. | [Figura 1 (p. 175)](#figura-1); [Figura 3 (p. 134)](#figura-3) |
| **Atitudes e Autonomia** | Perfil de aceitação tecnológica (tecnófilos vs. tecnófobos) e uso autônomo vs. assistido. | Barbosa; Silva, 2010, cap. 5, seç. 5.2, p. 135; cap. 6, p. 175. | [Figura 1 (p. 175)](#figura-1); [Figura 2 (p. 135)](#figura-2) |
| **Perfil de Tarefas** | Distinção entre tarefas primárias (débitos/CNH) e secundárias (agendamento/simulado). | Barbosa; Silva, 2010, cap. 5, seç. 5.2, p. 135; cap. 6, p. 175. | [Figura 1 (p. 175)](#figura-1); [Figura 2 (p. 135)](#figura-2) |

Fonte: elaborado pelos autores (2026), com base em Barbosa e Silva (2010).

<!-- Páginas conferidas no PDF de Barbosa e Silva (2010) em 15/10/2026: dados demográficos, educação e experiência com computadores estão na seç. 5.2, p. 134; atitudes, conhecimento do domínio e tarefas, na p. 135; os grupos de atributos (idade, experiência, atitudes e tarefas primárias), na p. 175. -->

<a id="figura-1"></a>

??? quote "Figura 1 – Trecho de Barbosa e Silva (2010, cap. 6, p. 175) sobre as características do perfil de usuário e os grupos de atributos"

    ![Trecho de Barbosa e Silva (2010, cap. 6, p. 175) sobre as características do perfil de usuário e os grupos de atributos](assets/p175_6.1.png)

    Fonte: Barbosa e Silva (2010, cap. 6, p. 175).

<a id="figura-2"></a>

??? quote "Figura 2 – Trecho de Barbosa e Silva (2010, cap. 5, seç. 5.2, p. 135) sobre atitudes, conhecimento do domínio, objetivos e tarefas do usuário"

    ![Trecho de Barbosa e Silva (2010, cap. 5, seç. 5.2, p. 135) sobre atitudes, conhecimento do domínio, objetivos e tarefas do usuário](assets/p135_5.2.png)

    Fonte: Barbosa e Silva (2010, cap. 5, seç. 5.2, p. 135).

<a id="figura-3"></a>

??? quote "Figura 3 – Trecho de Barbosa e Silva (2010, cap. 5, seç. 5.2, p. 134) sobre os tipos de dados coletados para caracterizar o usuário"

    ![Trecho de Barbosa e Silva (2010, cap. 5, seç. 5.2, p. 134) sobre os tipos de dados coletados para caracterizar o usuário](imagens/perfis-e-personas/01.jpg)

    Fonte: Barbosa e Silva (2010, cap. 5, seç. 5.2, p. 134).

## 3. Caracterização e Classificação das Tarefas do Usuário

A caracterização das tarefas agrupa as atividades de interação conforme sua relevância e frequência de execução em **Tarefas Primárias** e **Tarefas Secundárias**.

> tarefas: quais são as tarefas do usuário que precisam ser apoiadas? Quais dessas são consideradas primárias, e quais são secundárias? Há quanto tempo realiza essas tarefas? São tarefas frequentes ou infrequentes? [...] (Barbosa; Silva, 2010, cap. 5, seç. 5.2, p. 135).

<!-- Citação conferida na Figura 2 (p. 135) em 15/10/2026. -->

### 3.1. Classificação das Tarefas no Portal Detran-DF

1. **Tarefas Primárias (Foco Principal do Usuário):**
   * **Consulta de Habilitação e Pontuação da CNH:** Acompanhamento situacional do condutor e verificação de infrações registradas no prontuário.
   * **Emissão de Débitos e Licenciamento Veicular (IPVA/CRLV-e):** Obtenção de guias de pagamento e emissão do documento digital de circulação.
   * **Registro de Auto de Infração / Fiscalização (Servidor/Agente):** Inserção e validação de autos de infração no sistema institucional restrito.

2. **Tarefas Secundárias (Atividades de Apoio e Preparação):**
   * **Agendamento de Atendimento Presencial:** Seleção de postos, datas e horários para serviços com necessidade de validação presencial.
   * **Consulta de Unidades, Postos e Credenciadas (CFCs):** Localização de pontos de atendimento oficial no Distrito Federal.
   * **Simulado Teórico de Habilitação:** Ferramenta de preparação e estudo para a prova teórica de 1ª CNH.

A Tabela 4 apresenta a fonte da classificação entre tarefas primárias e secundárias.

**Tabela 4 – Fundamentação teórica para classificação das tarefas primárias e secundárias**

| Categoria da Tarefa | Descrição no Projeto | Fonte Bibliográfica no Livro | Comprovação visual (foto do livro) |
| :--- | :--- | :--- | :--- |
| **Tarefas Primárias e Secundárias** | Definição dos conceitos e identificação das categorias de tarefas apoiadas pelo sistema. | Barbosa; Silva, 2010, cap. 5, seç. 5.2, p. 135; cap. 6, p. 175. | [Figura 2 (p. 135)](#figura-2); [Figura 1 (p. 175)](#figura-1) |

Fonte: elaborado pelos autores (2026), com base em Barbosa e Silva (2010).

## 4. Mapeamento de Perfis de Usuário e Personas Vinculadas

### 4.1. Perfil 1: Condutor Habilitado

#### A. Perfil de Usuário
* **Quem Utiliza:** Pessoa que possui habilitação e utiliza os serviços do Detran relacionados à sua condição de condutor.
* **Objetivos e Tarefas:** Consultar informações da CNH e pontuação, esclarecer dúvidas sobre habilitação e localizar o serviço adequado. Como tarefas secundárias, guardar resultados, consultar orientações e procurar atendimento.
* **Conhecimento, Frequência e Contexto:** Conhecimento de trânsito superior à familiaridade com procedimentos administrativos. Acesso via celular ou computador, de forma autônoma ou assistida.
* **Possíveis Obstáculos:** Siglas pouco conhecidas, dificuldade para distinguir serviços semelhantes, recuperação de acesso e incerteza sobre a conclusão da solicitação.
* **Recorte de agendamento de biometria:** Condutores que precisam marcar a coleta biométrica acessam o serviço de forma pontual. A escolha da unidade, da data e do horário depende da disponibilidade para comparecer. Quando surge um imprevisto, precisam localizar a marcação, conseguir outro horário e saber qual agendamento está válido.

#### B. Persona Vinculada: João Paulo (O Condutor com Pouco Tempo)
* **Status:** Persona Primária (Representa o condutor comum).
* **Identidade:** João Paulo, 43 anos, morador de Ceilândia. Concluiu o ensino médio e trabalha como taxista autônomo com renda variável.
* **Frase de Impacto (*Quote*):**
  > *"Preciso consultar minha CNH e entender se tenho algo para resolver."*
* **Relação com Tecnologia e Contexto:** Experiência intermediária com aplicativos e bom conhecimento prático de condução. Acessa via celular com dados móveis durante pausas no trabalho.
* **Frequência e Expectativas:** Acesso mensal ou mediante notificação. Busca entender sua situação sem perder tempo de trabalho.

#### C. Fluxo de Tarefa da Persona (João Paulo)
1. Durante uma pausa, acessa o canal oficial e localiza a consulta de CNH.
2. Realiza a identificação exigida pelo serviço e consulta suas informações.
3. Interpreta o resultado e verifica se existe uma orientação relevante.
4. Se necessário, procura o serviço indicado ou um canal de atendimento.
5. Guarda o registro disponível e sabe como retomar a consulta.
* **Resultado Esperado:** Resumo claro da situação, explicação de termos técnicos e boa usabilidade em dispositivos móveis.

<a id="persona-carlos"></a>

#### D. Persona Vinculada: Carlos (O Condutor que Precisa Encaixar a Biometria na Rotina)

* **Status:** Proto-persona secundária do perfil Condutor Habilitado, com foco no agendamento e no gerenciamento da biometria.
* **Identidade:** Carlos Mendes, 32 anos, morador de Samambaia. Tem ensino médio completo e trabalha como auxiliar de logística em escala de turnos.
* **Frase de Impacto (*Quote*):**
  > *"Se meu turno mudar, quero conseguir trocar o horário e saber qual data ficou valendo."*
* **Relação com Tecnologia e Contexto:** Usa WhatsApp e aplicativos bancários diariamente. Acessa o portal do Detran-DF quando precisa resolver um serviço e costuma preencher formulários no notebook em casa. Acompanha mensagens pelo celular.
* **Objetivos e Tarefas:** Agendar a coleta biométrica em uma unidade de fácil acesso e ajustar o horário se o trabalho impedir o comparecimento.
* **Relacionamentos:** Consulta a escala e combina folgas ou trocas de turno com o supervisor e os colegas.
* **Frequência e Expectativas:** Usa o agendamento de forma pontual. Espera conferir unidade, data e horário antes de confirmar e, se precisar alterar a marcação, receber uma confirmação clara com os novos dados.

#### E. Fluxo de Tarefa da Persona (Carlos)

1. Consulta sua escala e acessa o agendamento presencial no Portal Detran-DF.
2. Seleciona Biometria, escolhe unidade, data e horário e informa o número de WhatsApp.
3. Confere os dados e confirma o agendamento.
4. Recebe o lembrete no WhatsApp. Diante de uma mudança de turno, seleciona **Reagendar** e escolhe outra data e horário.
5. Confirma a alteração e confere a nova marcação na conversa.
* **Resultado Esperado:** Carlos identifica a data e o horário válidos e compreende que a vaga anterior foi liberada.

### 4.2. Perfil 2: Candidato à Habilitação

#### A. Perfil de Usuário
* **Quem Utiliza:** Pessoa que pretende iniciar ou está passando pelo processo de obtenção da primeira CNH.
* **Objetivos e Tarefas:** Entender requisitos e próximos passos oficiais. Como tarefas secundárias, consultar credenciadas (CFCs), localizar postos de atendimento e utilizar recursos de preparação (ex.: simulado teórico).
* **Conhecimento, Frequência e Contexto:** Pouca experiência com o domínio de trânsito. Uso concentrado em smartphones e notebooks.
* **Possíveis Obstáculos:** Dificuldade para interpretar siglas, distinguir 1ª habilitação de CNH definitiva e identificar informações atualizadas.

#### B. Persona Vinculada: Camila (A Candidata que Precisa de Orientação)
* **Status:** Persona Secundária.
* **Identidade:** Camila, 19 anos, moradora de Taguatinga. Estagiária, cursa graduação e busca obter a 1ª CNH.
* **Frase de Impacto (*Quote*):**
  > *"Eu sei usar aplicativos, mas preciso entender por onde começar minha habilitação."*
* **Relação com Tecnologia e Contexto:** Usa aplicativos com facilidade, mas é leiga em serviços de trânsito. Acessa pelo celular no transporte público e pelo notebook em casa.
* **Frequência e Expectativas:** Consulta informações semanalmente durante a preparação. Precisa organizar os próximos passos de forma clara.

#### C. Fluxo de Tarefa da Persona (Camila)
1. Acessa o canal oficial e procura orientação sobre primeira habilitação.
2. Lê as informações vigentes e identifica o que se aplica à sua situação.
3. Anota os requisitos informados e as dúvidas a esclarecer.
4. Consulta credenciadas ou recursos de preparação quando pertinentes.
5. Confirma a próxima ação e guarda as orientações.
* **Resultado Esperado:** Linguagem acessível, explicação de siglas e indicação explícita da próxima etapa obrigatória.

### 4.3. Perfil 3: Servidor ou Agente do Detran

#### A. Perfil de Usuário
* **Quem Utiliza:** Profissional que utiliza sistemas institucionais para atendimento, análise administrativa ou fiscalização de trânsito.
* **Objetivos e Tarefas:** Consultar informações de trabalho, registrar/analisar demandas autorizadas e lavrar autos de infração.
* **Conhecimento, Frequência e Contexto:** Uso frequente associado à jornada de trabalho, com alto conhecimento do domínio e treinamento prévio.
* **Possíveis Obstáculos:** Volume elevado de trabalho, interrupções frequentes, campos de formulário ambíguos, risco de registro duplicado e instabilidade de conexão em campo.

#### B. Persona Vinculada: Ricardo (O Agente que Precisa Registrar com Precisão)
* **Status:** Stakeholder / Perfil Profissional Interno.
* **Identidade:** Ricardo, 39 anos, morador de Sobradinho. Agente de trânsito com ensino superior completo.
* **Frase de Impacto (*Quote*):**
  > *"Preciso ter certeza de que o registro está correto e foi enviado uma única vez."*
* **Relação com Tecnologia e Contexto:** Conhecimento profissional do domínio e experiência intermediária a avançada em sistemas institucionais. Utiliza equipamento corporativo em campo e desktop na unidade.
* **Frequência e Expectativas:** Acesso diário/frequente. Exige rastreabilidade e confirmação inequívoca das operações realizadas.

#### C. Fluxo de Tarefa da Persona (Ricardo)
1. Acessa o sistema institucional autorizado para sua atividade.
2. Localiza a função pertinente e registra os dados da fiscalização.
3. Revisa as informações e trata eventuais avisos do sistema antes da confirmação.
4. Confirma a operação e verifica o estado do registro.
5. Em caso de falha, segue o procedimento de suporte sem repetir o envio.
* **Resultado Esperado:** Validação de campos, distinção transparente entre registro pendente e enviado, e prevenção de duplicidades.

## 5. Síntese Comparativa dos Perfis e Personas

A Tabela 5 resume o foco e o critério de sucesso de cada persona.

**Tabela 5 – Matriz resumo das personas do projeto**

| Perfil / Persona | Foco Principal da Interação | Critério de Sucesso |
| :--- | :--- | :--- |
| **Condutor Habilitado**<br>(João Paulo) | Acompanhar a situação da CNH e resolver pendências. | Compreende o resultado da consulta e identifica a próxima ação sem perder tempo. |
| **Condutor Habilitado**<br>(Carlos) | Agendar e reagendar a coleta biométrica. | Identifica a data e o horário válidos após o reagendamento. |
| **Candidato à Habilitação**<br>(Camila) | Aprendizagem e orientação para obtenção da 1ª CNH. | Identifica o próximo passo oficial e o canal adequado para atendimento. |
| **Servidor / Agente do Detran**<br>(Ricardo) | Execução de atividades institucionais autorizadas. | Verifica o estado e a rastreabilidade da operação sem duplicidade. |

Fonte: elaborado pelos autores (2026), com base em Rosa (2026) e no [storyboard de João Vitor](../../entrega-5/integrantes/joao-vitor/storyboard.md) para o caso de Carlos.

## 6. Cenários de Uso das Personas

Os cenários a seguir descrevem situações de uso das quatro proto-personas e organizam cada narrativa pelos sete elementos característicos de um cenário: ambiente ou contexto, atores, objetivos, planejamento, ações, eventos e avaliação.

### 6.1. Cenário de João Paulo
**Consulta da Situação da CNH Durante uma Pausa no Trabalho**

> **Natureza do cenário:** Situação hipotética construída a partir da proto-persona. Os acontecimentos e as respostas do sistema são propostos para análise de IHC e precisam de validação; não descrevem telas ou procedimentos reais do Detran-DF.

**Narrativa do Cenário**

Durante uma pausa entre corridas, João Paulo estaciona o táxi em um local seguro e utiliza o celular para consultar a situação de sua CNH no canal oficial do Detran-DF. Como depende da habilitação para trabalhar, deseja entender se existe alguma informação que exija uma providência.

Ele localiza a consulta de CNH, realiza a identificação solicitada e acessa o resultado. Ao encontrar um termo administrativo que não conhece, procura uma explicação nas orientações disponíveis. Nesse momento, a conexão móvel oscila e interrompe o carregamento. João retoma o acesso, confere novamente as informações e identifica o canal adequado para esclarecer sua dúvida. Antes de voltar ao trabalho, guarda as orientações para consultá-las depois.

**Elementos Característicos do Cenário**

* **Ambiente ou Contexto:** João está em uma pausa de sua jornada como taxista, com o veículo estacionado. Utiliza um celular com dados móveis e dispõe de pouco tempo. Sua necessidade é acompanhar a própria habilitação, independentemente de ser proprietário do veículo que dirige.
* **Atores:** João Paulo, de 43 anos, morador de Ceilândia, taxista autônomo e com ensino médio completo. Possui experiência intermediária com aplicativos, conhece a prática da condução e tem dúvidas sobre procedimentos administrativos menos frequentes. Prefere linguagem direta e tenta resolver suas demandas sozinho.
* **Objetivos:** Consultar a situação da CNH, compreender o resultado e identificar possíveis providências ou canais de atendimento, reduzindo o tempo de interrupção do trabalho.
* **Planejamento:** João decide começar pela consulta de CNH no canal oficial. Pretende verificar o resultado, procurar explicações para termos desconhecidos e guardar as informações. Caso a dúvida permaneça, planeja buscar atendimento em outro momento.
* **Ações:** Acessa o canal oficial, localiza o serviço, realiza a identificação exigida, lê o resultado e consulta as orientações. Após a interrupção, retoma o acesso, verifica as informações e guarda o conteúdo relevante.
* **Eventos:** O serviço apresenta o resultado da consulta e um termo administrativo desconhecido por João. A conexão móvel oscila, interrompendo o carregamento. Quando o acesso é restabelecido, ele consegue continuar a consulta.
* **Avaliação:** João interpreta as informações para decidir se precisa tomar alguma providência. Percebe que realizar uma consulta não significa ter feito uma solicitação. Considera a tarefa concluída quando entende sua situação e sabe onde esclarecer a dúvida restante.

### 6.2. Cenário de Camila
**Identificação dos Primeiros Passos para Obter a Primeira CNH**

> **Natureza do cenário:** Situação hipotética construída a partir da proto-persona. Os acontecimentos e as respostas do sistema são propostos para análise de IHC e precisam de validação; não descrevem telas ou procedimentos reais do Detran-DF.

**Narrativa do Cenário**

Em casa, depois do estágio, Camila acessa pelo celular o canal oficial do Detran-DF para descobrir como iniciar o processo de obtenção da primeira CNH. Ela utiliza aplicativos com facilidade, mas ainda não conhece os procedimentos de habilitação e precisa organizar seus próximos passos de acordo com seu orçamento.

Durante a navegação, encontra informações sobre primeira habilitação e CNH definitiva. Inicialmente, fica em dúvida sobre qual opção corresponde à sua situação. Ao ler as orientações, identifica a seção de primeira habilitação e passa a anotar os requisitos informados e as dúvidas que precisa esclarecer.

Camila também encontra um recurso de simulado teórico e cogita se ele faz parte do início da solicitação. Após consultar a descrição, distingue a preparação para a prova da solicitação do serviço. Para ler os textos mais longos, utiliza o notebook. Ao terminar, guarda as orientações e identifica o canal indicado para confirmar a próxima ação.

**Elementos Característicos do Cenário**

* **Ambiente ou Contexto:** Camila está em casa, após o estágio, planejando obter sua primeira habilitação. Começa pelo celular e utiliza o notebook para leituras mais longas. Seu orçamento é limitado, e ela precisa compreender o processo antes de organizar as etapas.
* **Atores:** Camila, de 19 anos, moradora de Taguatinga, com ensino médio completo, estudante de graduação e estagiária. Tem facilidade com aplicativos e formulários, mas é iniciante nos serviços de trânsito. Prefere agir com autonomia e confirmar dúvidas em canais oficiais.
* **Objetivos:** Compreender como iniciar a primeira habilitação, identificar os requisitos informados, organizar os próximos passos e localizar o canal adequado para esclarecer dúvidas.
* **Planejamento:** Camila decide consultar primeiro as informações oficiais, identificar o serviço correspondente à sua situação e anotar requisitos e dúvidas. Pretende consultar recursos de preparação e credenciadas quando forem pertinentes, antes de confirmar a próxima ação.
* **Ações:** Acessa o canal oficial, procura primeira habilitação, lê as orientações e compara as opções encontradas. Anota informações, consulta a descrição do simulado, continua a leitura no notebook e guarda as orientações e o canal de atendimento.
* **Eventos:** O portal apresenta opções relacionadas à primeira habilitação e à CNH definitiva, além de um recurso de simulado teórico. Essas informações provocam dúvidas iniciais sobre o serviço adequado e sobre a função do simulado.
* **Avaliação:** Camila conclui que primeira habilitação corresponde à sua situação. Compreende que um recurso de preparação não representa, por si só, uma solicitação de serviço. Avalia que conseguiu se orientar quando pode explicar qual é a próxima ação e onde confirmar as dúvidas restantes.

### 6.3. Cenário de Ricardo
**Verificação de um Registro Após Interrupção da Conexão**

> **Natureza do cenário:** Situação hipotética construída a partir da proto-persona. Os acontecimentos e as respostas do sistema são propostos para análise de IHC e precisam de validação; não descrevem telas ou procedimentos reais do Detran-DF.

**Narrativa do Cenário**

Durante uma atividade externa de fiscalização, Ricardo utiliza um equipamento institucional autorizado para registrar informações de uma ocorrência. Ele acessa o sistema restrito correspondente à sua função e preenche os dados necessários.

Antes de confirmar a operação, revisa as informações. O sistema apresenta um aviso sobre um campo que precisa ser conferido. Ricardo verifica o dado e faz a correção. Ao confirmar a operação, a conexão é interrompida antes que ele consiga visualizar o resultado do envio.

Como não sabe se a operação foi concluída, Ricardo decide verificar o estado do registro antes de tentar novamente. Quando consegue retomar o acesso, consulta as informações disponíveis sobre a operação. Se o estado permanecer indefinido, procura o suporte institucional e segue o encaminhamento indicado. Seu propósito é garantir a precisão do registro e evitar um envio duplicado.

**Elementos Característicos do Cenário**

* **Ambiente ou Contexto:** Ricardo está em uma atividade externa de fiscalização, sujeito a interrupções e variações de conexão. Utiliza equipamento institucional e sistema restrito autorizado para suas atribuições. O registro da ocorrência acontece nesse ambiente profissional.
* **Atores:** Ricardo, de 39 anos, morador de Sobradinho, com ensino superior e agente de trânsito. Possui conhecimento profissional do domínio e experiência intermediária a avançada com ferramentas institucionais. A equipe de suporte participa caso ele precise esclarecer um impedimento técnico.
* **Objetivos:** Registrar corretamente as informações da ocorrência, confirmar o estado da operação, evitar duplicidade e manter a possibilidade de localizar e acompanhar o registro.
* **Planejamento:** Ricardo decide preencher os dados e revisá-los antes da confirmação. Planeja tratar os avisos apresentados e verificar o resultado da operação. Caso ocorra uma falha, pretende consultar o estado do registro antes de repetir qualquer envio e buscar suporte se necessário.
* **Ações:** Acessa o sistema autorizado, localiza a função pertinente, preenche os dados, revisa os campos e corrige a informação indicada pelo aviso. Confirma a operação, retoma o acesso após a interrupção e consulta o estado do registro. Se a dúvida persistir, aciona o suporte institucional.
* **Eventos:** O sistema apresenta um aviso de validação. Depois da correção e da confirmação, a conexão é interrompida antes da visualização do resultado. Ao retomar o acesso, Ricardo encontra as informações disponíveis sobre o estado da operação ou identifica que precisa de suporte para esclarecê-lo.
* **Avaliação:** Ricardo interpreta o aviso para identificar a correção necessária. Após a interrupção, reconhece que a ausência de confirmação visível não permite concluir se o envio ocorreu. Avalia a tarefa como concluída quando consegue verificar o estado do registro e sua correção; se isso não for possível, identifica o encaminhamento institucional adequado.

<a id="cenario-carlos"></a>

### 6.4. Cenário de Carlos

**Reagendamento da biometria após mudança de turno**

> **Natureza do cenário:** Situação hipotética construída a partir do storyboard e do protótipo de papel do agendamento de biometria.

**Narrativa do Cenário**

Em casa, Carlos acessa o Portal Detran-DF pelo notebook para marcar a coleta biométrica durante o processo de renovação da CNH. Ele seleciona **Biometria**, escolhe uma unidade e um horário compatível com sua escala, informa seu número de WhatsApp e confere os dados antes de confirmar.

Perto da data marcada, seu supervisor altera o turno e Carlos percebe que estará trabalhando no horário reservado. Quando recebe o lembrete no WhatsApp, toca em **Reagendar**, escolhe uma nova data e um novo horário e confirma a mudança. A conversa mostra os dados do novo atendimento e informa que a vaga anterior foi liberada.

**Elementos Característicos do Cenário**

* **Ambiente ou Contexto:** Carlos agenda a biometria pelo notebook em casa e usa o celular para reagendar após a mudança na escala de trabalho.
* **Atores:** Carlos Mendes, de 32 anos, auxiliar de logística, usa o portal e o WhatsApp. O supervisor comunica a mudança de turno.
* **Objetivos:** Marcar a coleta biométrica e manter um horário compatível com o trabalho.
* **Planejamento:** Carlos consulta sua escala antes de marcar o atendimento e, diante do imprevisto, verifica quais horários disponíveis cabem na nova escala.
* **Ações:** Seleciona o serviço, escolhe unidade, data e horário, informa o contato e confirma no portal. No WhatsApp, abre o lembrete, seleciona **Reagendar** e confirma outro horário.
* **Eventos:** O supervisor comunica a mudança de turno. Carlos recebe um lembrete do atendimento e, após a alteração, a confirmação do reagendamento.
* **Avaliação:** Carlos considera a tarefa concluída quando consegue identificar a data e o horário válidos e entende que a vaga anterior foi liberada.

Fonte: elaborado por João Vitor (2026), com base no [storyboard](../../entrega-5/integrantes/joao-vitor/storyboard.md) e no [protótipo de papel](../../entrega-6/integrantes/joao-vitor/prototipo-papel.md).

## 7. Validação Proposta e Próximos Passos

Como estas personas foram inicialmente modeladas como **proto-personas** (hipóteses de trabalho), recomenda-se a execução das seguintes etapas em entregas futuras:

1. **Entrevistas e Observação:** Entrevistar participantes pertencentes aos três perfis e observar a execução de tarefas reais ou simuladas.
2. **Registro de Problemas:** Tabular dúvidas, erros cometidos, taxas de conclusão e necessidades de ajuda externa.
3. **Refinamento do Artefato:** Comparar os dados coletados em campo com o comportamento previsto das proto-personas e atualizar as hipóteses.
4. **Procedimentos Éticos:** Garantir a participação voluntária, assinatura do Termo de Consentimento Livre e Esclarecido (TCLE) e evitar a coleta de dados pessoais sensíveis.

## Referências

As referências seguem a NBR 6023 (ABNT, 2018).

ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. *NBR 6023*: informação e documentação: referências: elaboração. Rio de Janeiro: ABNT, 2018.

BARBOSA, Simone Diniz Junqueira; SILVA, Bruno Santana da. *Interação Humano-Computador*. Rio de Janeiro: Elsevier, 2010.

COURAGE, Catherine; BAXTER, Kathy. *Understanding your users*: a practical guide to user requirements methods, tools, and techniques. San Francisco: Morgan Kaufmann, 2005.

DEPARTAMENTO DE TRÂNSITO DO DISTRITO FEDERAL. *Detran Digital: Portal de Serviços*. Brasília, DF, 2026. Disponível em: https://portal.detran.df.gov.br. Acesso em: 25 set. 2026.

ROSA, Henrique Schneider Fernandes da. *Lista de verificação*: perfil de usuário / PerfilPersonas2. Projeto de Interação Humano-Computador, UnB/FGA, 2026.

SALES, André Barros de. *Plano de Ensino: Interação Humano Computador (FGA0173), 02/2026, Turma 01, v1*. Brasília: Universidade de Brasília, 2026.

## Agradecimentos e uso de IA generativa

**Uso de IA generativa nesta página.** Em 15/10/2026, o Claude (Anthropic) foi utilizado, a pedido de Henrique Schneider, para: reorganizar a página no modelo de artefato da disciplina (tabela de contribuição, histórico, numeração das seções e legendas); conferir no PDF de Barbosa e Silva (2010) as páginas das citações e corrigir as que estavam divergentes (pp. 134, 135 e 175); exibir as fotos das pp. 135 e 175, que já estavam no repositório, como Figuras 1 e 2; e substituir o marcador `caminho_imagem_p136_p175.png` pelas figuras existentes. Em 17/10/2026, a ferramenta foi usada para recortar do PDF do livro a foto do trecho da p. 134 (Figura 3). Perfis, personas, cenários e argumentos não foram alterados. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 10/11/2026 e 15/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para substituir, no histórico de versões, o revisor genérico ou vazio por Gabriel Robson, indicado por Henrique Schneider como revisor, sem alterar o conteúdo da página.

Em 22/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para citar no texto o portal do Detran-DF e a NBR 6023, que estavam só nas referências, a partir da inspeção de Fagan da Entrega 8. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 22/11/2026, a pedido de Henrique Schneider, o Claude (Anthropic) foi usado para trocar o revisor Gabriel Robson, que deixou o grupo, por Alexandre Vilar e João Vitor no histórico de versões e sinalizar os ex-integrantes na tabela de contribuição; os revisores foram indicados por Henrique Schneider. A ferramenta não é autora do artefato e seu uso não exime os autores da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 29/11/2026, João Vitor utilizou o ChatGPT (OpenAI) como apoio à redação e à organização da ficha de Carlos e do cenário de reagendamento, com base no storyboard e no protótipo de papel elaborados por João Vitor.

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para exibir as fotos das fontes (Figuras 1 a 3) no mesmo formato recolhível das abas dos integrantes, sem alterar o conteúdo. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).

Em 30/11/2026, o Claude (Anthropic) foi usado por Henrique Schneider para preencher os campos de revisor que estavam por verificar com o nome sorteado entre Alexandre Vilar e João Vitor, marcado como “revisão pendente”; nenhuma revisão foi registrada como feita. A ferramenta não é autora do artefato e seu uso não exime o autor da responsabilidade sobre o conteúdo (SALES, 2026, p. 3).
