# TPU/CNJ — movimentos para atos de Fazenda Pública

Fonte: webservice público do SGT/CNJ (https://sgt.cloud.cnj.jus.br/api/v1/soap), consultado em 01/12/2026 com `~/.claude/skills/gabinete-criminal-tjba/scripts/tpu_consulta.py` (todos os códigos abaixo foram devolvidos pelo webservice com este nome e este pai). Na extensão do Chrome não há script: vale o **nome e o código que o PJe mostrar na tela**, desde que coincidam com esta tabela. Se o PJe oferecer só um subconjunto, escolha o mais específico disponível e avise o juiz. **Nunca invente código.**

Estrutura: **1 Magistrado** → `193 Julgamento` (`385 Com Resolução do Mérito`; `218 Sem Resolução de Mérito`), `3 Decisão`, `11009 Despacho`.

Notação: `pai → filho` quando o PJe pede o movimento em dois níveis.

## A. Sentença (193 Julgamento)

| Situação | Movimento | Código |
|---|---|---|
| Ação ordinária procedente | Procedência | **219** (pai 385) |
| Ação ordinária improcedente | Improcedência | **220** (pai 385) |
| Procedência em parte | Procedência em Parte | **221** (pai 385) |
| MS: segurança concedida | Concessão → Segurança | **210 → 442** (pai 385) |
| MS: segurança denegada (mérito) | Denegação → Segurança | **212 → 446** (pai 385) |
| MS: segurança concedida em parte | Concessão em Parte → Segurança | **214 → 450** (pai 385) |
| Decadência ou prescrição pronunciada | Pronúncia de Decadência ou Prescrição | **471** (pai 385) |
| Extinção da execução ou do cumprimento (pagamento, satisfação) | Extinção da execução ou do cumprimento da sentença | **196** (pai 385) |
| Homologação de acordo em execução/cumprimento | Homologação de Acordo em Execução ou em Cumprimento de Sentença | **14099** (pai 385) |
| Homologação de transação | Homologação de Transação | **466** (pai 385) |
| Embargos de declaração acolhidos | Acolhimento de Embargos de Declaração | **198** (pai 385) |
| Embargos acolhidos em parte | Acolhimento em parte de Embargos de Declaração | **871** (pai 385) |
| Embargos não acolhidos | Não-Acolhimento de Embargos de Declaração | **200** (pai 385) |
| Extinção sem mérito, gênero | Extinção | **456** (pai 218) — escolher o filho abaixo |
| — indeferimento da petição inicial | Indeferimento da petição inicial | **454** |
| — ausência de pressupostos processuais | Ausência de pressupostos processuais | **459** |
| — ausência das condições da ação | Ausência das condições da ação | **461** |
| — desistência | Desistência | **463** |
| — perda do objeto | Perda do objeto | **12325** |
| — litispendência, coisa julgada ou perempção | Perempção, litispendência ou coisa julgada | **460** |
| — incompetência territorial | Incompetência territorial | **11378** |
| — incompetência em razão da pessoa | Incompetência em razão da pessoa | **11379** |
| — cancelamento da dívida ativa (EF) | Cancelamento de Dívida Ativa | **12298** |
| — ausência de requerimento administrativo prévio | Ausência de Requerimento Administrativo Prévio | **14848** |
| — paralisação por negligência das partes | Paralisação por negligência das partes | **457** |

## B. Decisão (código 3)

| Situação | Movimento | Código |
|---|---|---|
| Liminar deferida (MS ou outra ação) | Concessão → Liminar | **817 → 339** |
| Liminar deferida em parte | Concessão em parte → Liminar | **888 → 892** |
| Liminar indeferida | Não-Concessão → Liminar | **968 → 792** |
| Liminar revogada | Revogação → Liminar | **157 → 348** |
| Tutela provisória deferida | Concessão → Tutela Provisória | **817 → 332** |
| Tutela provisória deferida em parte | Concessão em parte → Tutela Provisória | **888 → 889** |
| Tutela provisória indeferida | Não-Concessão → Tutela Provisória | **968 → 785** |
| Tutela provisória revogada | Revogação → Tutela Provisória | **157 → 347** |
| Gratuidade deferida | Concessão → Gratuidade da Justiça | **817 → 787** |
| Gratuidade indeferida | Não-Concessão → Gratuidade da Justiça | **968 → 334** |
| Gratuidade em parte | Concessão em parte → Gratuidade da Justiça | **888 → 15103** |
| Decisão que deferiu pedido (genérico) | deferimento | **12444** |
| Deferimento em parte (genérico) | Deferimento em Parte | **15086** |
| Indeferimento (genérico) | Indeferimento | **12455** |
| Impugnação ao cumprimento de sentença, acolhida | Impugnação ao Cumprimento de Sentença → Acolhimento | **14231 → 14232** |
| Impugnação ao cumprimento acolhida em parte | Impugnação ao Cumprimento de Sentença → Acolhimento em Parte | **14231 → 14234** |
| Impugnação ao cumprimento, rejeitada | Impugnação ao Cumprimento de Sentença → Rejeição (ou Não-Acolhimento, 14233) | **14231 → 14235** |
| Impugnação aos cálculos de liquidação, acolhida | Impugnação aos Cálculos de Liquidação → Acolhimento | **15061 → 15062** |
| Cálculos de liquidação, acolhida em parte | Impugnação aos Cálculos de Liquidação → Acolhimento em Parte | **15061 → 15063** |
| Homologação de cálculos | Homologação → Homologação de Cálculos | **378 → 15589** |
| Exceção de pré-executividade rejeitada | Rejeição → Exceção de pré-executividade | **138 → 788** |
| Exceção de pré-executividade acolhida em parte | Acolhimento em Parte de Exceção de Pré-Executividade | **15366** |
| Exceção de pré-executividade acolhida (total) | Acolhimento de exceção → de pré-executividade | **133 → 335** (se extinguir a execução, o ato é sentença: ver A, 196 ou 471) |
| Expedição de precatório/RPV (decisão que determina) | Determinação → Expedição de precatório/rpv | **1013 → 12457** |
| Determinação de diligência | Determinação → Determinação de Diligência | **1013 → 12648** |
| Determinação de arquivamento | Determinação → Arquivamento | **1013 → 12430** |
| Bloqueio, penhora ou arresto (art. 854 CPC; não contra a Fazenda) | Determinação → Bloqueio, Penhora ou Arresto | **1013 → 11382** |
| Indisponibilidade de bens (improbidade) | Determinação → Indisponibilidade de bens | **1013 → 12040** |
| Emenda à inicial | Determinação → Emenda à Inicial | **1013 → 15085** |
| Sobrestamento por **recurso especial repetitivo** | Suspensão ou Sobrestamento → Recurso Especial repetitivo | **25 → 11975** |
| Sobrestamento por **repercussão geral (RE)** | Suspensão ou Sobrestamento → Recurso Extraordinário com repercussão geral | **25 → 265** |
| Sobrestamento por **IRDR** | Suspensão ou Sobrestamento → Incidente de Resolução de Demandas Repetitivas | **25 → 12098** |
| Sobrestamento por **IAC** | Suspensão ou Sobrestamento → Por Incidente de Assunção de Competência - IAC | **25 → 14968** |
| Sobrestamento por controle concentrado (ADI/ADC/ADPF) | Suspensão ou Sobrestamento → Por Ação de Controle Concentrado de Constitucionalidade | **25 → 14971** |
| Sobrestamento por Tema com relevância no STJ | Por Recurso Especial com Relevância da Questão Federal Reconhecida | **25 → 15780** |
| Sobrestamento a depender de outra causa | Suspensão ou Sobrestamento → A depender do julgamento de outra causa, de outro juízo ou declaração incidente | **25 → 272** |
| Suspensão da execução pela expedição de precatório | Suspensão ou Sobrestamento → Por Expedição de Precatório | **25 → 15247** |
| Suspensão da execução pela expedição de RPV | Suspensão ou Sobrestamento → Por Expedição de RPV | **25 → 15248** |
| Prescrição intercorrente (art. 921, § 4º, CPC / art. 40 LEF) | Suspensão ou Sobrestamento → Prescrição intercorrente (art. 921, § 4º, CPC) | **25 → 12259** |
| Levantamento da suspensão | Levantamento da Suspensão ou Dessobrestamento | **12067** |
| Liminar prejudicada | Liminar Prejudicada | **12359** |

## C. Despacho (11009)

| Situação | Movimento | Código |
|---|---|---|
| Mero expediente (intimar, notificar, juntar, vista, prazo) | Mero expediente | **11010** (pai 11009) |
| Determinação de citação | Determinação de Citação | **15216** |
| Requisição de informações (ex.: notificar autoridade no MS) | Requisição de Informações | **11020** |
| Ordenação de entrega de autos (vista ao MP/PGE) | Ordenação de entrega de autos | **11019** |
| Concessão (despacho que concede prazo/pedido) | Concessão | **11023** |
| Suspensão ou sobrestamento (despacho) | Suspensão ou Sobrestamento | **11025** (filhos: 11018 recebimento de embargos à execução; 15238 homologação de acordo; outros) |
| Levantamento da suspensão (despacho) | Levantamento da Suspensão ou Dessobrestamento | **12068** |
| Expedição de alvará de levantamento | Expedição de alvará de levantamento | **12548** |

## D. Requisição de pagamento (expedição pela secretaria, não é ato do juiz)

`48 → 12165 Requisição de Pagamento` → `12166 Precatório` / `12173 Pequeno Valor`. Registre como movimento da secretaria; no ato do juiz, use **1013 → 12457** (decisão que determina a expedição).

## Regras de escolha

1. Use o movimento **mais específico** que o PJe oferecer; genérico (12444, 12455) só se não houver específico.
2. Decisão que **sobresta** por tema repetitivo/RG/IRDR: lance o movimento de sobrestamento do item B (25 → …), não "mero expediente".
3. Sentença de MS: **210 → 442** (concedida) ou **212 → 446** (denegada). Extinção do MS sem mérito (art. 485 CPC; art. 6º, § 5º, Lei 12.016/2009): **218 → 456 →** filho.
4. Se o PJe já lançar sozinho um movimento equivalente ao salvar o ato, **não duplique**.
5. Na extensão do Chrome, confira nome e código **na tela**; se divergirem desta tabela, não lance: salve o ato e avise o juiz.
