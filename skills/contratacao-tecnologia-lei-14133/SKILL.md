---
name: contratacao-tecnologia-lei-14133
description: "Analisar processo de compra ou contratação de tecnologia (software, licenças, SaaS, nuvem, hardware, desenvolvimento, suporte, telecom, segurança da informação) sob a Lei 14.133/2021: fase preparatória (DFD, ETP, riscos, TR, pesquisa de preços), escolha entre licitação, dispensa, inexigibilidade e ata de registro de preços, minuta de contrato, SLA, LGPD, fiscalização. Dispara em \"compra de tecnologia\", \"contratação de TIC\", \"termo de referência\", \"ETP\", \"pesquisa de preços\", \"dispensa\", \"inexigibilidade\", \"ata de registro de preços\", \"licença de software\", \"nuvem\", \"SLA\", \"contrato de TI\", \"adesão à ata\"."
---

# Contratação de tecnologia (Lei 14.133/2021)

Use junto com `analise-processo-administrativo` (método e saída) e `glossario-tecnologico-juridico` (tradução dos termos técnicos). Cite apenas o que tem certeza; o resto leva `[VERIFICAR]`. Valores de dispensa, índices e instruções normativas mudam: sempre “conferir vigência e valor atualizado”.

## 1. Quadro normativo de referência (conferir vigência)

- **Lei 14.133/2021**: fase preparatória (art. 18); definições de ETP e TR (art. 6º); valor estimado e pesquisa de preços (art. 23); contratação direta (arts. 72 a 75); contratos (arts. 89 e seguintes; cláusulas necessárias no art. 92); fiscalização (art. 117); controle prévio de legalidade pela assessoria jurídica (art. 53); aplicação subsidiária a ajustes (art. 184).
- **Decretos e regulamentos federais** (se a esfera for federal): plano de contratações anual (Decreto 10.947/2022); sistema de registro de preços (Decreto 11.462/2023); pesquisa de preços (IN SEGES nº 65/2021); contratação de soluções de TIC pelos órgãos do SISP (IN SGD/ME nº 94/2022) [todos: VERIFICAR vigência e redação atual].
- **Segurança e dados**: LGPD (Lei 13.709/2018, em especial arts. 23 a 30, 37 a 40, 46 a 48); Lei de Acesso à Informação (Lei 12.527/2011); Marco Civil da Internet (Lei 12.965/2014); Política Nacional de Segurança da Informação (Decreto 9.637/2018); normas do GSI/PR sobre segurança da informação e computação em nuvem [VERIFICAR número e vigência].
- **Esfera estadual/municipal**: verifique decreto/regulamento local de aplicação da Lei 14.133. Se o usuário tem pasta de normativos, **ela prevalece**.

## 2. Roteiro de análise

### 2.1 Fase preparatória (art. 18)
Confira, nesta ordem, a existência **e a coerência entre si** de:
1. Documento de formalização da demanda (quem pede, por quê, para quando).
2. Previsão no plano de contratações anual / PDTIC (ou justificativa de contratação não prevista).
3. **ETP**: necessidade; requisitos; quantidades e memória de cálculo; levantamento de mercado e alternativas (inclusive software livre, solução já existente em outro órgão, desenvolvimento interno); estimativa de valor; justificativa de parcelamento ou não; resultados pretendidos; providências prévias; contratações correlatas; impactos; **conclusão sobre a viabilidade** (art. 18, §1º) [VERIFICAR incisos].
4. **Análise de riscos** (matriz) e plano de tratamento.
5. **TR**: objeto, fundamentação, descrição da solução, requisitos, modelo de execução e gestão, critérios de medição e pagamento, seleção do fornecedor, estimativa de preço, adequação orçamentária (art. 6º, XXIII).
6. **Pesquisa de preços**: parâmetros usados e justificativa; mínimo de fontes; data; tratamento de outliers; coerência com o valor do TR e do orçamento (art. 23).
7. **Reserva/previsão orçamentária** compatível com o valor e o exercício.
8. Equipe de planejamento e, na esfera federal, aprovação conforme a norma de TIC aplicável [VERIFICAR].

### 2.2 Escolha da forma de contratar
- **Licitação** (pregão para bens e serviços comuns; concorrência nos demais casos): confira se a solução é “comum” e a justificativa do critério de julgamento.
- **Dispensa** (art. 75): por valor (limites atualizados por decreto) ou por hipótese específica; exige justificativa de preço e da escolha do contratado (art. 72). Atenção ao **fracionamento** de despesa.
- **Inexigibilidade** (art. 74): fornecedor exclusivo (exige comprovação de exclusividade; declaração do fabricante não basta se houver revendedores no mercado), serviço técnico especializado de natureza predominantemente intelectual, etc. Em TIC, o erro mais comum é tratar “marca preferida” como “exclusividade”.
- **Adesão a ata de registro de preços** (“carona”): exige estudo de vantajosidade, anuência do órgão gerenciador e do fornecedor, observância dos limites; confira se o objeto da ata atende **integralmente** à necessidade [VERIFICAR art. 86 e decreto de SRP].
- **Contratação entre entes públicos / estatais de TI** (art. 75, IX e hipóteses afins): compatibilidade do preço com o mercado e criação da entidade para esse fim [VERIFICAR].

### 2.3 Minuta de contrato — cláusulas que não podem faltar em TIC
- Objeto e escopo mensuráveis; entregáveis; critérios de aceite.
- **Níveis de serviço (SLA/IMR)**: indicadores, metas, forma de medição, glosas proporcionais.
- Prazo e vigência (conferir regras de vigência para serviços contínuos e para TIC) [VERIFICAR arts. 105 a 114].
- Preço, reajuste (índice setorial adequado, p.ex. índice de custo de TIC [VERIFICAR]) e repactuação.
- **Propriedade intelectual** de código, customizações, documentação e dados; licenças, sublicenciamento, escrow do código-fonte quando crítico.
- **Dados**: LGPD (papéis de controlador e operador, finalidade, instruções, subcontratados, incidentes, auditoria, retorno e eliminação ao fim); sigilo; localização dos dados (território nacional?) [ver glossário].
- **Segurança da informação**: requisitos mínimos, controle de acesso, logs, testes, tratamento de vulnerabilidades, notificação de incidente em prazo definido.
- **Continuidade e saída**: transferência de conhecimento, portabilidade dos dados em formato aberto, prazo de transição, vedação de refém tecnológico (lock-in).
- Subcontratação (limites), garantia contratual (art. 96 e seguintes), seguros, sanções (arts. 155 a 163) e processo sancionatório.
- Gestão e fiscalização: gestor, fiscal técnico, fiscal administrativo; rotina de reuniões e relatórios.
- Cláusula anticorrupção/integridade (Lei 12.846/2013), conflito de interesses, publicidade (PNCP, art. 94) [VERIFICAR].
- Matriz de alocação de riscos, quando a contratação a exigir.

### 2.4 Vantajosidade (perguntas-padrão à área técnica)
1. Qual é a necessidade pública e o que acontece se nada for contratado?
2. Existe solução já contratada/disponível (outro órgão, software livre, ARP vigente)? Por que não serve?
3. Como o preço se compara ao de contratações similares? Há desconto por escala ou pacote?
4. Que dependência a solução cria (formato proprietário, API fechada, dados presos)? Qual o custo de sair?
5. Quais dados pessoais ou sigilosos passam pela solução e onde ficam?
6. Quem opera e mantém depois da entrega? Há custo recorrente oculto (treinamento, licença por usuário, suporte)?
7. Qual o impacto se o fornecedor falhar por 1 hora, 1 dia, 1 semana?

## 3. Alertas vermelhos (peça saneamento antes de seguir)

- Valor do ETP, do TR, da pesquisa e da reserva orçamentária que **não batem**.
- Pesquisa de preços com uma única fonte, cotações de empresas vinculadas, ou preços sem data.
- Especificação com marca/modelo sem justificativa; requisitos que só um fornecedor atende.
- “Exclusividade” comprovada por simples carta do próprio interessado.
- Fracionamento para ficar abaixo do limite de dispensa.
- Contrato sem SLA, sem cláusula de dados, sem plano de saída.
- Ausência de designação formal de gestor e fiscais.
- Ressalvas do parecer jurídico anterior ignoradas.

## 4. Saída

Aplique `analise-processo-administrativo/references/modelo-parecer.md`, incluindo: classificação da forma de contratar; checklist (use a seção B de `checklist-instrucao.md`); análise das cláusulas de TIC acima; perguntas à área técnica; matriz de riscos; veredicto; linha para a planilha.
