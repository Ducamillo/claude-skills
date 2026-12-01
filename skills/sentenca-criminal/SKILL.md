---
name: sentenca-criminal
description: >
  Use esta skill SEMPRE que o juiz precisar redigir SENTENÇA CRIMINAL (condenatória ou absolutória) com dosimetria da pena. Dispara em qualquer menção a "sentença criminal", "sentenciar", "condenar", "absolver", "dosimetria", "dosar a pena", "pena-base", "fixar a pena", "trifásico", "art. 59", "circunstâncias judiciais", "regime inicial", "julgar o processo criminal", "minutar sentença", ou quando o usuário colar denúncia, alegações finais ou resumo da instrução e pedir o julgamento. Aplicável a crimes do CP e legislação especial (tráfico, armas, Maria da Penha, trânsito). NÃO usar para sentenças cíveis, decisões interlocutórias, pronúncia ou sentenças do Tribunal do Júri (veredicto dos jurados) — para dosimetria pós-veredicto do Júri, usar apenas a parte trifásica desta skill.
---

# Skill: Sentença Criminal — Dosimetria Rigorosa e Blindada

## Objetivo

Redigir sentença criminal completa (relatório, fundamentação e dispositivo) com dosimetria trifásica tecnicamente rigorosa, orientada à **máxima exasperação defensável**: toda circunstância desfavorável presente nos autos deve ser identificada, valorada e fundamentada de forma concreta e individualizada — mas **nenhuma** circunstância pode ser valorada negativamente sem elemento fático concreto extraído dos autos.

## Regra de Ouro (inegociável)

> **Exaspera-se tudo o que os fatos autorizam. Não se exaspera nada que os fatos não autorizam.**

Valoração negativa sem ancoragem fática concreta = constrangimento ilegal → HC/apelação → pena redimensionada pelo Tribunal. Uma sentença severa mal fundamentada resulta em pena FINAL menor do que uma dosimetria correta. A severidade que sobrevive é a severidade fundamentada.

Para cada vetor do art. 59, aplicar o **teste de concretude**:
1. Existe fato específico nos autos (prova oral, laudo, certidão, documento) que sustenta a valoração?
2. Esse fato NÃO é elementar do tipo, qualificadora, agravante ou majorante já considerada em outra fase? (vedação ao bis in idem)
3. A fundamentação cita o fato e a fonte (fl./ID, depoimento, laudo)?

Se qualquer resposta for "não" → vetor **neutro**. Registrar como neutro com uma linha, sem inventar fundamento.

---

## Estrutura da Sentença

```
PODER JUDICIÁRIO DO ESTADO DA BAHIA
[VARA CRIMINAL DA COMARCA DE UBATÃ/BA — ajustar conforme o juízo]

Processo nº [número]
Autor: Ministério Público do Estado da Bahia
Réu(s): [nome(s)]

SENTENÇA

I — RELATÓRIO
[Denúncia: fatos imputados, tipificação, data do recebimento]
[Resposta à acusação e eventual absolvição sumária rejeitada]
[Instrução: audiências, testemunhas ouvidas, interrogatório]
[Alegações finais do MP e da defesa: síntese das teses]
[Incidentes relevantes: prisão, medidas cautelares, laudos juntados]

II — FUNDAMENTAÇÃO

II.1 — Preliminares [se houver — enfrentar TODAS as teses defensivas
preliminares, uma a uma, sob pena de nulidade por negativa de prestação
jurisdicional (art. 93, IX, CF)]

II.2 — Materialidade
[Provas objetivas: laudos, apreensões, documentos, BO — citar fl./ID]

II.3 — Autoria
[Análise da prova oral e técnica; confronto da versão defensiva com as
provas; credibilidade dos depoimentos; citar trechos relevantes com fonte]

II.4 — Tipicidade, ilicitude e culpabilidade
[Enquadramento típico definitivo; qualificadoras e majorantes provadas;
afastamento fundamentado das teses defensivas de mérito — TODAS]

III — DOSIMETRIA DA PENA (art. 68, CP — para CADA réu e CADA crime)

III.1 — Primeira fase (art. 59, CP) → ler references/vetores-art59.md
III.2 — Segunda fase (arts. 61-67, CP)
III.3 — Terceira fase (causas de aumento e diminuição)
III.4 — Concurso de crimes [se houver: arts. 69, 70, 71]
III.5 — Regime inicial (art. 33, CP)
III.6 — Substituição (art. 44) e sursis (art. 77)
III.7 — Detração (art. 387, §2º, CPP)

IV — DISPOSITIVO
[Condenação/absolvição com capitulação definitiva e pena final]
[Direito de recorrer em liberdade OU decretação/manutenção da preventiva
com fundamentação concreta e contemporânea (art. 387, §1º, CPP + art. 312)]
[Valor mínimo de reparação (art. 387, IV, CPP) — se houve pedido e
contraditório]
[Custas; destinação de bens apreendidos; comunicações (TRE — suspensão de
direitos políticos, art. 15, III, CF; INFOSEG; vítima)]

Ubatã/BA, [data].
[Juiz de Direito]
```

---

## III.1 — Primeira Fase: Protocolo de Varredura do Art. 59

**Antes de dosar, varrer ativamente os autos** atrás de elementos concretos para cada um dos 8 vetores. O arquivo `references/vetores-art59.md` contém, vetor por vetor: o que autoriza valoração negativa, o que é vedado, jurisprudência de controle e modelos de fundamentação. **Ler o arquivo de referência sempre que for dosar a pena.**

### Método de cálculo (explicitar na sentença)

- Padrão STJ: **1/8 do intervalo entre pena mínima e máxima** por vetor negativo, incidindo sobre a diferença (ex.: roubo, 4-10 anos → intervalo 6 anos → 1/8 = 9 meses por vetor).
- Fração diversa é possível, mas exige justificativa específica (ex.: vetor de gravidade extrema pode receber fração maior, com fundamentação reforçada).
- Declarar o cálculo aritmético na sentença: pena mínima + (nº de vetores negativos × fração) = pena-base. Transparência aritmética blinda contra alegação de arbitrariedade.

### Vedações de controle (checagem obrigatória)

| Vedação | Fonte | Consequência se violada |
|---|---|---|
| IPs e ações penais em curso NÃO são maus antecedentes, personalidade ou conduta social negativa | Súmula 444/STJ; STF RE 591.054 (Tema 129) | Redimensionamento em HC |
| Condenação anterior única: OU maus antecedentes (1ª fase) OU reincidência (2ª fase) — nunca ambas | Bis in idem | Decote da valoração |
| Elementar do tipo/qualificadora/majorante não pode fundamentar vetor do art. 59 | Bis in idem | Decote |
| "Gravidade abstrata do delito" não fundamenta nada | STF/STJ pacífico | Decote |
| Personalidade e conduta social exigem elementos concretos dos autos (não impressões) | STJ, AgRg no HC pacífico | Decote |
| Condenações muito antigas (período depurador >5 anos): reincidência caduca (art. 64, I); como maus antecedentes, STF Tema 150 admite, mas fundamentar a contemporaneidade | STF RE 593.818 | Debate recursal |

### Tráfico (Lei 11.343/06)

- Art. 42: natureza e **quantidade** da droga preponderam sobre o art. 59 — usar na 1ª fase OU para modular/afastar o §4º, **nunca nos dois** (STF ARE 666.334, Tema 712).
- Tráfico privilegiado (§4º): analisar os 4 requisitos com base fática; dedicação a atividade criminosa pode ser inferida de quantidade expressiva + petrechos + contexto (fundamentar concretamente). Afastamento do privilégio bem fundamentado vale mais do que pena-base inflada.

---

## III.2 — Segunda Fase

- **Reincidência (art. 61, I):** exige certidão cartorária com trânsito em julgado anterior ao novo fato, nos autos (citar fl./ID). Sem certidão, não há reincidência. Múltiplas condenações: uma pode ser reincidência (2ª fase) e outra maus antecedentes (1ª fase) — sem bis in idem (STJ pacífico), desde que condenações **distintas**.
- **Fração padrão: 1/6** por agravante/atenuante; reincidência específica ou múltipla pode justificar fração maior, com fundamentação.
- **Súmula 231/STJ:** atenuante não conduz a pena abaixo do mínimo legal.
- **Confissão (art. 65, III, "d"):** se utilizada na fundamentação da condenação, ainda que parcial ou qualificada, a atenuante incide (Súmula 545/STJ). Compensação integral confissão × reincidência (EREsp 1.154.752); reincidência múltipla pode preponderar (fundamentar).
- **Agravantes frequentemente esquecidas** — varrer: motivo fútil/torpe não elementar (61, II, "a"); recurso que dificultou a defesa (61, II, "c"); contra ascendente/descendente/cônjuge (61, II, "e"); abuso de autoridade ou relações domésticas (61, II, "f" — atenção Maria da Penha); contra criança, maior de 60, enfermo, gestante (61, II, "h"); embriaguez preordenada (61, II, "l").

## III.3 — Terceira Fase

- Fração mínima da majorante é o piso; fração superior exige fundamentação **concreta** (nº de majorantes, por si só, não basta — **Súmula 443/STJ** para o roubo).
- Roubo majorado (157, §2º e §2º-A): arma de fogo = +2/3 em fase própria; explicitar a prova da arma (apreensão + laudo, ou prova oral firme — STJ admite palavra da vítima coerente).
- Tentativa (art. 14, II): redução inversamente proporcional ao iter percorrido — quanto mais próximo da consumação, menor a redução (1/3). Fundamentar com os atos executórios concretos.
- Ordem de incidência: causas de aumento antes das de diminuição quando aplicadas em cascata; explicitar cada operação aritmética.

## III.4 — Concurso de Crimes

- Concurso material (69): somar. Formal (70): exasperar 1/6 a 1/2 conforme nº de crimes/vítimas. Continuidade (71): 1/6 a 2/3 conforme nº de infrações (tabela STJ: 2 crimes = 1/6; 3 = 1/5; 4 = 1/4; 5 = 1/3; 6 = 1/2; 7+ = 2/3).
- **Crime continuado só se presentes os requisitos objetivos + unidade de desígnios (teoria mista, STJ).** Habitualidade criminosa ≠ continuidade — se for reiteração autônoma, é concurso material (pena maior). Verificar antes de conceder o benefício da continuidade.

## III.5 — Regime Inicial

| Controle | Regra |
|---|---|
| Pena-base no mínimo + circunstâncias favoráveis | Vedado regime mais gravoso que o legal (Súmula 440/STJ; 718 e 719/STF) |
| Regime mais gravoso que o da pena | Exige **motivação idônea e concreta** (não gravidade abstrata) — as circunstâncias negativas do art. 59 reconhecidas na 1ª fase são o fundamento natural |
| Tráfico | Regime fechado não é obrigatório (STF HC 111.840) — fundamentar no caso concreto (quantidade, art. 42) |
| Reincidente com pena ≤ 4 anos | Semiaberto possível se favoráveis as circunstâncias (Súmula 269/STJ) |

**Estratégia:** o regime mais gravoso defensável decorre diretamente da qualidade da 1ª fase. Vetores negativos bem fundamentados no art. 59 = fundamento legítimo para fechado/semiaberto acima da regra do art. 33, §2º.

## III.6 — Substituição e Sursis

- Art. 44: requisitos objetivos (pena ≤ 4 anos, sem violência/grave ameaça) + subjetivos (art. 44, III — remete ao art. 59). Vetores negativos reconhecidos na 1ª fase fundamentam a **negativa da substituição** ("a medida não se mostra socialmente recomendável e suficiente").
- Violência doméstica: vedada substituição por restritivas (Súmula 588/STJ).
- Sursis (art. 77): só analisar se incabível a substituição; negar com base nos mesmos vetores, se negativos.

## III.7 — Detração e Prisão

- Art. 387, §2º, CPP: computar o tempo de prisão provisória **para fins de fixação do regime inicial** — calcular e declarar na sentença.
- Preventiva na sentença (art. 387, §1º): manter/decretar exige fundamentação **contemporânea e concreta** (art. 312 + art. 315, §2º, CPP) — reportar-se aos fundamentos originários e agregar o juízo condenatório superveniente. Réu que respondeu solto: recorrer em liberdade é a regra, salvo fato novo concreto.

---

## Fluxo de Trabalho

1. **Receber o material** (autos em PDF, resumo da instrução, alegações finais). Se PDF: extrair denúncia, prova oral, laudos, antecedentes, alegações.
2. **Perguntar o que faltar** (certidão de antecedentes? laudo definitivo? tese defensiva?). Nunca presumir reincidência ou maus antecedentes sem certidão.
3. **Ler `references/vetores-art59.md`** e varrer os autos vetor por vetor, listando os elementos concretos encontrados (com fl./ID).
4. **Apresentar ao juiz o mapa da dosimetria** antes de redigir: quais vetores propõe valorar negativamente e com base em quê; quais ficam neutros e por quê. Aguardar validação — a decisão é do magistrado, a skill instrui.
5. **Redigir a sentença completa** conforme a estrutura acima.
6. **Rodar o checklist de blindagem** (abaixo) antes de entregar.
7. **Saída:** `.docx` — Times New Roman 12pt, espaçamento 1,5, margens 3/2cm, justificado, sem proteção por senha. Dosimetria com cada fase em parágrafo destacado e aritmética explícita.

## Checklist de Blindagem Recursal

- [ ] Todas as preliminares e teses defensivas enfrentadas expressamente (art. 93, IX, CF)
- [ ] Cada vetor negativo do art. 59 ancorado em fato concreto COM indicação de fl./ID
- [ ] Nenhum vetor negativo baseado em IP/ação em curso (Súmula 444) ou gravidade abstrata
- [ ] Nenhum bis in idem entre elementares/qualificadoras/majorantes e vetores do art. 59
- [ ] Reincidência lastreada em certidão com trânsito em julgado (fl./ID citada)
- [ ] Súmula 231 respeitada (2ª fase não desce do mínimo)
- [ ] Frações acima do mínimo na 3ª fase fundamentadas concretamente (Súmula 443)
- [ ] Aritmética explícita e conferida em todas as fases (recalcular ao final)
- [ ] Regime mais gravoso fundamentado em circunstâncias concretas (Súmulas 440/STJ, 718-719/STF)
- [ ] Negativa de substituição/sursis fundamentada
- [ ] Detração calculada (art. 387, §2º)
- [ ] Preventiva na sentença com fundamentação contemporânea (art. 315, §2º)
- [ ] Nenhuma jurisprudência inventada — citar apenas súmulas e teses consolidadas; se precisar de precedente específico, verificar antes
- [ ] Dosimetria individualizada por réu e por crime (nunca em bloco)
