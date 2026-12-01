# PJe e TJBA — Contexto empírico

Eixo empírico-institucional da dissertação. Detalhes sobre a arquitetura do PJe e a organização do TJBA que devem ancorar a discussão sobre onde e como agentes de IA podem operar.

## 1. PJe — Processo Judicial Eletrônico

### O que é
Sistema desenvolvido pelo CNJ em parceria com tribunais para tramitação eletrônica unificada. Hoje é o sistema mais difundido no Judiciário brasileiro.

### Arquitetura técnica (alto nível)
- Backend Java EE; banco PostgreSQL.
- Front-end web; aplicativo móvel (PJe Mobile).
- API REST e SOAP para integração externa (advogados, sistemas de tribunais).
- Módulos: distribuição, autuação, intimações, audiências, expedição, atos do magistrado, atos do servidor.
- **Tabelas de movimentos e classes processuais** (TPU — Tabelas Processuais Unificadas do CNJ) — ponto crítico para classificação automatizada.

### Pontos de entrada para agentes de IA
Onde a automação faz sentido — e onde a dissertação pode propor inserção de agentes:

- **Distribuição e classe**: validação automática da classe processual indicada.
- **Triagem de petições**: separar urgência (custódia, tutela, habeas corpus) de rotina.
- **Análise de admissibilidade documental**: existência de procuração, comprovante de pagamento de custas, peças obrigatórias.
- **Minuta de despacho**: ato ordinatório (intimação, juntada, ciência), despacho de mero expediente, conclusão para sentença.
- **Cálculo de prazo**: contagem em dias úteis (CPC), com feriados locais (Bahia tem feriados específicos).
- **Expedição de mandados, ofícios, alvarás**: preenchimento de templates.
- **Pesquisa de jurisprudência interna**: busca semântica em decisões anteriores do próprio juízo.
- **Análise de cumprimento**: verificar se o cumprido coincide com o ordenado.
- **Identificação de processos correlatos**: mesmo réu, mesmo objeto, conexão.

### Limites técnicos atuais
- Heterogeneidade de implementações entre tribunais (PJe 1.x, 2.x, com customizações).
- API restritiva — muitos tribunais não permitem leitura/escrita externa via API por questões de segurança.
- Documentos em PDF de qualidade variável (escaneados, com OCR ruim).
- Volumes massivos de dados não estruturados.

### Iniciativas oficiais de IA sobre PJe
- **Sinapses** — plataforma de IA do CNJ.
- **Codex** — base de jurisprudência indexada.
- **Vitor** (STF) — classificação de recursos extraordinários por tema de repercussão geral.
- **Athos** (STJ).
- **Soluções de tribunais**: Toth (TJRO), Sigma (TJMG), entre outras.
- **Justiça 4.0 / Núcleos de Justiça 4.0** — desenho institucional para tramitação 100% digital.

## 2. TJBA — Tribunal de Justiça do Estado da Bahia

### Estrutura institucional
- 1º grau: comarcas (entrâncias inicial, intermediária, final), com varas especializadas e cumulativas.
- 2º grau: Câmaras Cíveis, Câmaras Criminais, Seções Cíveis, Tribunal Pleno, Órgão Especial.
- Corregedoria-Geral da Justiça (CGJ-BA) — regulamentação dos serviços extrajudiciais e judiciais de 1º grau.

### A comarca de Ubatã
Comarca de entrância inicial, no sul da Bahia. Vara única (cumulativa) ou vara criminal isolada. **Esta é a vivência do autor.** Características relevantes para o estudo:
- Volume processual médio para a entrância.
- Quadro de servidores reduzido — escrivão, técnicos judiciários, analistas.
- Múltiplas competências cumuladas (no caso do autor: Vara Criminal + 134ª Zona Eleitoral).
- Realidade de cartório onde o impacto de qualquer ganho de produtividade é desproporcionalmente sentido — se um agente de IA economiza 10% do tempo da secretaria, isso é 10% de capacidade liberada para o que importa.

### Estado da arte da IA no TJBA
- **Adoção do Sinapses (CNJ)** — verificar atos.
- **Pje-TJBA** — implantação plena.
- **Sistema Sapiens** ou similares de gestão.
- Iniciativas locais — confirmar com o usuário e via portal TJBA.
- Pacto Nacional do Judiciário pela IA — adesão.

> **Importante**: o usuário tem acesso direto à realidade institucional do TJBA. A skill deve **apoiar** a redação a partir do que ele observa, não substituir a observação. Quando o pedido envolver dados do TJBA, peça ao usuário que confirme ou forneça o dado específico.

## 3. Fluxo típico de uma secretaria de vara — descrição etnográfica

Esta é a base empírica para falar de "onde o agente entra". Descrição em prosa para inspirar vinhetas:

> A manhã na secretaria começa com a triagem do que entrou na noite anterior. O analista abre o painel do PJe e percorre a fila. Há petições de juntada de procuração, manifestações sobre intimações, pedidos de tutela urgente que precisam subir imediatamente para o gabinete, pedidos de habilitação que demandam verificação de cadastro, alvarás vencidos a renovar. Cada uma dessas peças exige uma decisão de roteamento: vai para mero expediente, vai para o juiz, vai para arquivo, retorna ao advogado. O que se faz nessa primeira hora desenha o ritmo do dia inteiro.

Eixos a explorar empiricamente:

- **Triagem matinal** (~1ª hora): roteamento.
- **Minutagem de despachos** (~ horas seguintes): preparação de atos.
- **Expedição** (intimações, ofícios, mandados).
- **Atendimento ao público / advogados**.
- **Audiências** (presenciais, por videoconferência, custódia).
- **Cumprimento de decisões** (verificar se o que foi feito coincide com o que foi ordenado).
- **Devolução ao gabinete** com conclusão (sentença, decisão).

Em **cada** uma dessas etapas, identifique:
1. O que é ato de impulso ordinatório (delegável a agente).
2. O que é ato decisório (indelegável, mas suscetível de minuta-rascunho).
3. O que envolve dado sensível (LGPD aplicada).
4. Onde está o gargalo de produtividade.
5. Onde está o risco de erro humano (que IA pode mitigar).
6. Onde está o risco de erro algorítmico (que humano deve mitigar).

## 4. Dados macro do Judiciário — Justiça em Números

Use o relatório anual **Justiça em Números (CNJ)** como fonte autoritativa para:

- Taxa de congestionamento.
- IPC-Jus (Índice de Produtividade Comparada).
- Tempo médio de baixa.
- Tempo médio entre fases.
- Acervo total e por classe.
- Servidores por magistrado.
- Custo do Poder Judiciário (% PIB, % orçamento).

> **Sempre confirmar a edição mais recente** via web_search antes de citar números. O relatório é anual; usar dados desatualizados desabona o trabalho.

## 5. Como articular o empírico no texto

A camada empírica funciona em três modos:

**Modo descritivo**: "no PJe, a fila de processos conclusos exibe..." — fixa o cenário.

**Modo diagnóstico**: "observa-se, na prática da Vara X, que 60% dos despachos diários são meramente ordinatórios, repetitivos, com baixa variabilidade decisória" — quantifica o problema.

**Modo prescritivo-antecipatório**: "esse padrão sugere o ponto preciso onde um agente de IA pode operar com baixo risco e alto ganho — a triagem inicial e a minutagem de impulso, sob revisão humana" — prepara o produto.

A sequência ideal em um capítulo empírico é descritivo → diagnóstico → prescritivo, para que o leitor já chegue ao Bloco V (Produto) com o terreno preparado.
