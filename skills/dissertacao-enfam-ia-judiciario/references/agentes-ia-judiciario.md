# Agentes de IA no Judiciário — Taxonomia, casos e riscos

Documento técnico-conceitual sobre o objeto central da dissertação: **agentes de IA aplicados a secretarias de varas e comarcas**.

## 1. O que é um "agente" — definição operacional

Adote, na dissertação, uma definição clara e citável de **agente**:

> Um agente é um sistema computacional que (i) percebe seu ambiente por meio de sensores ou entradas de dados, (ii) delibera ou raciocina sobre essas percepções com base em objetivos pré-definidos, e (iii) executa ações sobre o ambiente por meio de atuadores ou interfaces, podendo aprender com a experiência (RUSSELL; NORVIG, 2021; WOOLDRIDGE, 2009).

Dimensões do agente:

| Dimensão | Espectro |
|---|---|
| **Autonomia** | reativo simples → autônomo deliberativo |
| **Aprendizagem** | regras fixas → ML supervisionado → RL → adaptativo contínuo |
| **Cooperação** | mono-agente → multi-agente coordenado |
| **Visibilidade** | caixa-preta → caixa-cinza → totalmente auditável |
| **Supervisão** | human-in-the-loop → on-the-loop → out-of-the-loop |

A dissertação argumenta, em geral, por agentes **deliberativos**, **supervisionados (in-the-loop ou on-the-loop)**, **auditáveis** e, quando possível, **multi-agentes especializados**.

## 2. IA preditiva, generativa, agêntica — distinção crucial

| Tipo | O que faz | Exemplo no Judiciário |
|---|---|---|
| **Preditiva** | Classifica, prevê, infere padrões | Vitor (STF) classificando recursos por tema |
| **Generativa** | Produz texto, imagem, código novos | LLM minutando rascunho de despacho |
| **Agêntica** | Orquestra ações no mundo, com ferramentas | Agente que recebe processo, classifica (preditiva), minuta (generativa) e protocola no PJe |

A IA **agêntica** subsume as outras duas. Um agente moderno tipicamente embute um LLM como núcleo deliberativo (motor de raciocínio), conectado a ferramentas (function calling) que executam ações no PJe — consultar processo, ler peças, classificar movimento, produzir minuta, salvar como rascunho, alertar o servidor.

## 3. Arquiteturas de agentes aplicáveis

### 3.1 Agente único com ferramentas (single-agent + tools)
Um LLM com acesso a um conjunto de funções (consultar PJe, ler PDF, gerar texto). Mais simples, suficiente para tarefas circunscritas.

### 3.2 Multi-agente especializado
Vários agentes com papéis distintos coordenados por orquestrador:
- **Triador** — classifica natureza da peça.
- **Pesquisador** — consulta jurisprudência/normas.
- **Redator** — produz minuta.
- **Revisor** — verifica conformidade (LGPD, formal, prazo).
- **Auditor** — registra trilha para revisão humana.

Vantagem: separação de responsabilidades, auditabilidade, especialização.

### 3.3 RAG (Retrieval-Augmented Generation)
Agente busca em base vetorial (jurisprudência local, normas, peças do próprio juízo) antes de gerar. **Crítico para reduzir alucinação** em contexto jurídico, onde inventar precedente é gravíssimo.

### 3.4 ReAct, Reflexion, planejamento hierárquico
Padrões de raciocínio (reasoning) que melhoram qualidade da deliberação. Citar como linha de pesquisa, sem entrar em detalhes técnicos excessivos — a dissertação é jurídica, não de engenharia.

## 4. Casos de uso na secretaria — mapa de aplicação

| Camada | Tarefa | Tipo de agente | Risco | Supervisão exigida |
|---|---|---|---|---|
| **Recepção** | Validar peça inicial (procuração, custas, requisitos do art. 319 CPC) | Verificador | baixo | on-the-loop |
| **Recepção** | Detectar urgência (HC, custódia, tutela) | Triador | médio (falso negativo crítico) | in-the-loop |
| **Cartório** | Minutar ato ordinatório (juntada, ciência, intimação simples) | Redator | baixo | on-the-loop |
| **Cartório** | Calcular prazo processual | Calculador | baixo | on-the-loop |
| **Cartório** | Identificar processos correlatos / prevenção | Pesquisador | médio | in-the-loop |
| **Cartório** | Expedir mandado/ofício a partir de modelo | Executor | baixo-médio | in-the-loop |
| **Gabinete** | Pesquisar jurisprudência interna do juízo | Pesquisador (RAG) | baixo | uso do juiz |
| **Gabinete** | Minutar relatório de sentença | Redator | médio | in-the-loop pelo juiz |
| **Gabinete** | Sugerir tipificação penal a partir de denúncia | Classificador | **alto** | in-the-loop estrito |
| **Gabinete** | **Decidir** (sentença, mérito) | — | **vedado** | indelegável |

Observe a regra de fundo: **quanto mais próximo do ato decisório**, mais estrita a supervisão; o ato de mérito é indelegável (CF, art. 93, IX; CPP/CPC; LGPD art. 20).

## 5. Riscos típicos — taxonomia para a dissertação

### 5.1 Riscos jurídico-constitucionais
- **Violação do princípio da motivação** (CF, art. 93, IX) — se o ato é "decidido" pelo agente sem fundamentação humana.
- **Violação do juiz natural** — se o agente desloca a competência decisória de fato.
- **Violação do contraditório** — se a parte não consegue confrontar o critério algorítmico.
- **Violação da inafastabilidade** (CF, art. 5º, XXXV) — se o agente filtra acessos.

### 5.2 Riscos de proteção de dados (LGPD)
- Tratamento sem base legal adequada.
- Cessão de dados a fornecedor (cloud) sem operador adequado.
- Vazamento de dados sensíveis (vara criminal: vítima, infração, antecedentes).
- Falha em direito de revisão (art. 20).

### 5.3 Riscos algorítmicos
- **Viés** — modelos treinados em decisões históricas reproduzem padrões discriminatórios (raça, classe, território).
- **Alucinação** — LLM inventa citação, jurisprudência, dispositivo.
- **Drift** — modelo degrada com o tempo se não é monitorado.
- **Adversarial** — manipulação por entrada maliciosa.
- **Opacidade** — caixa-preta sem explicabilidade.

### 5.4 Riscos institucionais
- **Dependência de fornecedor** (vendor lock-in).
- **Custos** infraestruturais (GPU, cloud).
- **Capacitação** insuficiente do quadro.
- **Resistência** dos servidores (ameaça percebida ao posto).
- **Sombras de governança** — uso paralelo, não-oficial, de ferramentas (servidor que cola texto em ChatGPT pessoal — clássico).

### 5.5 Riscos epistêmicos
- **Crise de autoria** — quem é autor de um ato gerado por agente?
- **Erosão da deliberação** — juiz/servidor para de exercer músculo crítico.
- **Homogeneização** — todos os tribunais decidirem igual porque usam o mesmo modelo.

A dissertação deve **mapear, ponderar e propor mitigações** para cada um desses, com a hierarquia: prevenção (design seguro) > detecção (monitoramento) > resposta (revisão humana, auditoria).

## 6. Princípios de governança a aplicar

Síntese a usar como linha de ação no produto final:

1. **Supervisão humana significativa** — não apenas formal; o humano deve ter capacidade real de revisão.
2. **Explicabilidade proporcional** — o nível de explicação exigido cresce com o impacto do ato.
3. **Auditabilidade integral** — toda interação agente-processo deve ser logada com data, hora, identificação do modelo, versão.
4. **Avaliação prévia de impacto** (algorithmic impact assessment).
5. **Ciclo de vida monitorado** — modelos têm versão, validade, métricas de qualidade.
6. **Transparência ao jurisdicionado** — a parte sabe que sua peça passou por agente de IA.
7. **Capacitação continuada** dos servidores e magistrados.
8. **Reversibilidade** — todo ato de agente é desfazível por humano competente.
9. **Não-discriminação** — testes antimaras estatísticas obrigatórios.
10. **Soberania de dados** — preferência por infraestrutura nacional/judiciária.

## 7. Como articular no texto

Em capítulos do Bloco II (Referencial) ou IV (Análise) que tratem de agentes:

- Defina **uma vez** o que é agente (com citação) e mantenha a definição constante.
- Distinga **claramente** preditivo/generativo/agêntico.
- Antes de propor uso, **mapeie o risco**.
- Antes de mapear o risco, **descreva o caso de uso concreto**.
- Antes do caso de uso, **localize a base normativa**.
- Sempre que possível, **antecipe a salvaguarda** que entrará no produto final.

A sequência completa em um parágrafo robusto: caso → norma → risco → salvaguarda → produto.
