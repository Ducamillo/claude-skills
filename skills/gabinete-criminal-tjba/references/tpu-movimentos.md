# TPU/CNJ — movimentos para atos criminais do gabinete

Fonte: webservice público do SGT/CNJ (https://sgt.cloud.cnj.jus.br/api/v1/soap), consultado em 18/11/2026. Os códigos abaixo são os **oficiais**. Antes de lançar qualquer código, o agente 5 reconfere com o script:

```bash
python3 -I ~/.claude/skills/gabinete-criminal-tjba/scripts/tpu_consulta.py M C 219      # por código
python3 -I ~/.claude/skills/gabinete-criminal-tjba/scripts/tpu_consulta.py M N "Prisão" # por nome
python3 -I ~/.claude/skills/gabinete-criminal-tjba/scripts/tpu_filhos.py M 385          # filhos de um item
```

O PJe do TJBA pode mostrar apenas um subconjunto dessa lista, com o mesmo nome. **Vale o nome e o código que o PJe mostrar na tela, desde que coincida com a TPU.** Se o PJe não oferecer o movimento recomendado, o agente escolhe o mais específico disponível e avisa o juiz.

Estrutura da TPU: **1 Magistrado** → `193 Julgamento` (385 Com Resolução do Mérito; 218 Sem Resolução de Mérito), `3 Decisão`, `11009 Despacho`.

## A. Sentença (Julgamento)

| Situação | Movimento | Código | Observação |
|---|---|---|---|
| Condenação total (pretensão punitiva procedente) | Procedência | **219** | pai 385. A TPU não tem item "condenação": usa-se Procedência |
| Condenação parcial (absolve de um fato, condena em outro; desclassificação com condenação) | Procedência em Parte | **221** | pai 385 |
| Absolvição (art. 386 CPP) | Improcedência | **220** | pai 385 |
| Absolvição sumária (art. 397 CPP) | Absolvição Sumária do art. 397-CPP | **11876** | pai 385 |
| Extinção da punibilidade, gênero | Extinção da Punibilidade ou da Pena | **973** | pai 385; escolher o filho abaixo |
| — prescrição | Prescrição | **11878** | filho de 973 |
| — morte do agente | Morte do agente | **1042** | filho de 973 |
| — cumprimento da pena | Cumprimento da Pena | **1050** | filho de 973 |
| — perdão judicial | Perdão judicial | **1048** | filho de 973 |
| — cumprimento de ANPP | Cumprimento de ANPP | **12735** | filho de 973 |
| — cumprimento da suspensão condicional do processo | Cumprimento da suspensão condicional do processo | **11411** | filho de 973 |
| — cumprimento de transação penal | Cumprimento de transação penal | **12028** | filho de 973 |
| — decadência ou perempção | Decadência ou perempção | **11879** | filho de 973 |
| — anistia, graça ou indulto | Anistia, graça ou indulto | **1043** | filho de 973 |
| Embargos de declaração acolhidos | Acolhimento de Embargos de Declaração | **198** | pai 385 |
| Embargos acolhidos em parte | Acolhimento em parte de Embargos de Declaração | **871** | pai 385 |
| Embargos não acolhidos | Não-Acolhimento de Embargos de Declaração | **200** | pai 385 |
| Homologação de transação penal | Homologação de Transação Penal | **12738** | pai 385 |

## B. Decisão (código 3)

| Situação | Movimento | Código |
|---|---|---|
| Recebimento da denúncia | Recebimento → Denúncia | **160 → 391** |
| Aditamento da denúncia recebido | Recebimento → Aditamento da denúncia | **160 → 388** |
| Rejeição da denúncia | Rejeição → Denúncia | **138 → 402** |
| Decretação de prisão preventiva | Decretação de Prisão Criminal → Preventiva | **108 → 353** |
| Decretação de prisão temporária | Decretação de Prisão Criminal → Temporária | **108 → 352** |
| Manutenção da prisão preventiva | Manutenção da Prisão Preventiva | **15032** (filho de 108) |
| Conversão do flagrante em preventiva | Conversão → Prisão em Flagrante em Prisão Preventiva | **7 → 12140** |
| Relaxamento do flagrante | Relaxamento do Flagrante | **12141** |
| Não-homologação de prisão em flagrante | Não-homologação de prisão em flagrante | **146** |
| Homologação de prisão em flagrante | Homologação → Prisão em flagrante | **378 → 175** |
| Concessão de liberdade provisória | Concessão → Liberdade provisória | **817 → 818** |
| Indeferimento de liberdade provisória | Não-Concessão → Liberdade Provisória | **968 → 12146** |
| Revogação da prisão | Revogação → Prisão | **157 → 128** |
| Medida cautelar diversa da prisão (concessão) | Concessão → Medida Cautelar Diversa da Prisão | **817 → 14682** |
| Medida cautelar diversa da prisão (revogação) | Revogação → Medida Cautelar Diversa da Prisão | **157 → 14683** |
| Prisão domiciliar (concessão) | Concessão → Prisão Domiciliar | **817 → 12148** |
| Medida protetiva (Maria da Penha), concessão | Concessão → Medida Protetiva da Lei Maria da Penha | **817 → 15486** |
| Medida protetiva (Maria da Penha), não concessão | Não-Concessão → Medida Protetiva da Lei Maria da Penha | **968 → 15488** |
| Medida protetiva (Maria da Penha), revogação | Revogação → Medida Protetiva da Lei Maria da Penha | **157 → 15489** |
| Descumprimento de medida protetiva (Maria da Penha) | Descumprimento de Medida Protetiva da Lei Maria Penha | **14681** |
| Prorrogação de medida protetiva (Maria da Penha) | Prorrogação de Medida Protetiva da Lei Maria da Penha | **15490** |
| Deferimento (genérico) | deferimento | **12444** |
| Deferimento em parte | Deferimento em Parte | **15086** |
| Indeferimento (genérico) | Indeferimento | **12455** |
| Quebra de sigilo telemático | Determinação → Quebra de sigilo telemático | **1013 → 12039** |
| Quebra de sigilo bancário | Determinação → Quebra de sigilo bancário | **1013 → 12038** |
| Quebra de sigilo fiscal | Determinação → Quebra de sigilo fiscal | **1013 → 12037** |
| Incidente de insanidade mental, suspensão | Suspensão ou Sobrestamento → Incidente de Insanidade Mental | **25 → 279** |
| Suspensão condicional do processo (art. 89 Lei 9.099) | Suspensão ou Sobrestamento → Suspensão Condicional do Processo | **25 → 264** |
| Homologação do ANPP | Homologação → Homologação do Acordo de Não Persecução Penal | **378 → 12733** |
| Revogação do ANPP | Revogação do Acordo de Não Persecução Penal | **12734** |
| Revogação da suspensão condicional do processo | Revogação da Suspensão Condicional do Processo | **12737** |
| Nomeação de defensor dativo | Nomeação → Defensor Dativo | **12300 → 12303** |
| Nomeação de perito | Nomeação → Perito | **12300 → 12306** |
| Declaração de incompetência | Declaração → Incompetência | **11 → 941** |
| Suspeição / impedimento | Declaração → Impedimento ou Suspeição | **11 → 269** |
| Unificação e soma de penas | Unificação e Soma de Penas | **12144** |
| Desclassificação de delito | Desclassificação de Delito | **12769** |
| Impronúncia / Pronúncia | Impronúncia / Pronúncia (filhos de 218) | **10961 / 10953** |
| Decisão de saneamento e organização | Decisão de Saneamento e Organização | **12387** |
| Outras decisões | Outras Decisões | **12163** (usar só se nada específico servir) |

## C. Despacho (código 11009)

| Situação | Movimento | Código |
|---|---|---|
| Mero expediente (padrão) | Mero expediente | **11010** |
| Determinação de citação | Determinação de Citação | **15216** |
| Ordenação de entrega de autos | Ordenação de entrega de autos | **11019** |
| Requisição de informações | Requisição de Informações | **11020** |
| Concessão (despacho), p.ex. assistência judiciária | Concessão → Assistência Judiciária Gratuita | **11023 → 11024** |
| Suspensão ou sobrestamento | Suspensão ou Sobrestamento | **11025** |
| Levantamento da suspensão | Levantamento da Suspensão ou Dessobrestamento | **12068** |
| Julgamento em diligência | Conversão → Julgamento em Diligência | **11021 → 11022** |
| Expedição de alvará | Expedição de alvará de levantamento | **12548** |
| Determinação de diligência | Determinação → Determinação de Diligência | **1013 → 12648** |
| Arquivamento | Determinação → Arquivamento | **1013 → 12430** |
| Designação de audiência | movimento **Audiência (970)** com o complemento de situação que o PJe pedir [CONFERIR na tela]; o PJe costuma lançá-lo ao agendar a audiência na pauta | **970** |

Observação: designação de audiência, juntada, expedição de mandado e intimação são movimentos que o próprio PJe lança ao executar a tarefa correspondente (agendar audiência, expedir expediente). O agente 5 não duplica um movimento que o sistema já lança sozinho.

## D. Como escolher

1. Escolher o movimento **mais específico** que descreve o que o juiz decidiu. Evitar "Outras decisões".
2. Sentença: o código descreve o resultado (procedência, improcedência, extinção...). Em sentença com condenação e absolvição de fatos distintos, usar 221.
3. Se um ato contém duas decisões (p.ex. recebe a denúncia e decreta cautelar), lançar os dois movimentos, se o PJe permitir múltiplos.
4. Sempre preencher o **complemento** que o PJe exigir para o movimento (p.ex. "tipo de prisão", "magistrado").
5. Na dúvida entre dois códigos plausíveis, usar o mais específico e listar a dúvida no relatório.
