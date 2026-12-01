---
name: sentenca-civel
description: "Use esta skill SEMPRE que o juiz precisar redigir SENTENÇA CÍVEL de mérito ou terminativa: procedência, improcedência, parcial procedência, extinção sem resolução de mérito, homologação. Dispara em menções a \"sentença cível\", \"minutar sentença\", \"sentenciar\" (em processo cível), \"julgar procedente\", \"julgar improcedente\", \"julgamento antecipado\", \"art. 487\", \"art. 485\", \"dano moral\", \"repetição de indébito\", \"ação de consumo\", \"ação declaratória de inexistência de débito\", \"negativação indevida\", \"empréstimo consignado fraudulento\", \"revisional\", \"obrigação de fazer\", \"ação de cobrança\", \"indenizatória\", \"juizado especial cível\", \"ação contra a Fazenda Pública\", ou quando o usuário colar inicial, contestação, réplica ou resumo dos autos cíveis e pedir o julgamento. Vale para Vara Cível, Consumo, JEC e Fazenda Pública. NÃO usar para sentença criminal, despachos, interlocutórias ou só admissibilidade da inicial.\n"
---

# Skill: Sentença Cível — Fundamentada e Blindada (art. 489, CPC)

## Objetivo

Redigir sentença cível completa (relatório, fundamentação e dispositivo) que resolva **todas** as questões postas, com consectários (juros, correção, honorários, custas) tecnicamente corretos e fundamentação que resista a embargos de declaração e apelação.

## Regra de Ouro

> **Decide-se o que foi pedido, com base no que foi provado, enfrentando tudo o que foi alegado.**

Três falhas derrubam sentença cível no Tribunal com mais frequência que erro de mérito:
1. **Omissão** — tese relevante não enfrentada (art. 489, §1º, IV) → embargos acolhidos ou nulidade.
2. **Julgamento fora do pedido** — extra, ultra ou citra petita (arts. 141 e 492).
3. **Consectários errados** — termo inicial de juros/correção, índice, base dos honorários. É onde a apelação mais reforma, mesmo quando o mérito é mantido.

Antes de redigir, montar o **mapa decisório**: lista de pedidos (com letra/item da inicial), lista de teses de defesa, preliminares e prejudiciais, pontos controvertidos e a prova que resolve cada um (com ID).

---

## Estrutura da Sentença

```
PODER JUDICIÁRIO DO ESTADO DA BAHIA
[VARA — COMARCA — ajustar conforme o juízo informado pelo usuário]

Processo nº [número]
Classe: [classe processual]
Autor(a): [nome]
Ré(u): [nome]

SENTENÇA

I — RELATÓRIO
[Inicial: causa de pedir, pedidos (enumerar), valor da causa, tutela de urgência]
[Decisão sobre tutela/gratuidade]
[Contestação: preliminares, prejudiciais e teses de mérito — sintetizar TODAS]
[Réplica]
[Saneamento/instrução: provas produzidas, audiência, perícia]
[Alegações finais, se houver]
(No JEC, art. 38 da Lei 9.099/95 dispensa o relatório — usar "Dispensado o relatório, nos termos do art. 38 da Lei 9.099/95" e um breve resumo dos fatos.)

II — FUNDAMENTAÇÃO

II.1 — Julgamento antecipado [se for o caso — art. 355, I ou II: justificar por que a prova é suficiente / desnecessidade de outras provas; indeferir requerimentos pendentes expressamente, para evitar alegação de cerceamento de defesa]

II.2 — Preliminares [uma a uma: ilegitimidade, falta de interesse, inépcia, incompetência, impugnação à gratuidade, conexão, coisa julgada, litispendência]

II.3 — Prejudiciais de mérito [prescrição e decadência — indicar prazo, termo inicial e fundamento legal]

II.4 — Mérito
  - Regime jurídico aplicável (CDC? CC? lei especial?)
  - Ônus da prova (art. 373) e eventual inversão (art. 6º, VIII, CDC) — lembrar que a inversão é regra de instrução
  - Análise de cada ponto controvertido com a prova correspondente (ID)
  - Enfrentamento de cada tese defensiva relevante
  - Cada pedido: acolhido/rejeitado e por quê
  - Quantificação (dano material, moral, indébito) com critério explícito

II.5 — Tutela de urgência [confirmar, conceder ou revogar na sentença; fixar astreintes com valor, periodicidade e teto, se cabível]

III — DISPOSITIVO
[Fórmula do art. 487, I (ou 485, inciso) — "JULGO PROCEDENTE / PARCIALMENTE PROCEDENTE / IMPROCEDENTE"]
[Itens numerados, um para cada pedido acolhido, com obrigação líquida ou parâmetros de liquidação]
[Consectários de cada condenação: índice + termo inicial da correção; taxa + termo inicial dos juros]
[Custas e honorários: percentual + base de cálculo; distribuição em caso de sucumbência recíproca; suspensão da exigibilidade se beneficiário da gratuidade (art. 98, §3º)]
[Remessa necessária, se Fazenda (art. 496) — ou dispensa fundamentada]
[Providências: "Interposta apelação, intime-se para contrarrazões e remetam-se os autos ao TJBA (art. 1.010, §3º)"; trânsito em julgado; arquivamento]

P.R.I.

[Comarca]/BA, [data].
[Juiz de Direito]
```

---

## Consectários — onde mais se erra

Ler `references/consectarios.md` **sempre** que houver condenação em dinheiro. Ele contém o regime de juros e correção antes e depois da Lei 14.905/2024, termos iniciais por tipo de dano, regras de honorários (art. 85 e Tema 1076/STJ) e o regime específico da Fazenda Pública.

Resumo operacional:
- **Dano moral:** correção desde o arbitramento (Súmula 362/STJ); juros desde o evento danoso se extracontratual (Súmula 54/STJ) ou desde a citação se contratual (art. 405, CC).
- **Dano material / indébito:** correção desde o desembolso (Súmula 43/STJ).
- **Honorários:** regra é 10%–20% sobre condenação/proveito econômico/valor da causa, nessa ordem (art. 85, §2º). Equidade (§8º) só quando inestimável, irrisório ou valor da causa muito baixo — nunca por valor elevado (Tema 1076/STJ).
- **Dano moral abaixo do pedido** não gera sucumbência recíproca (Súmula 326/STJ).

## Matérias recorrentes

- **Direito do consumidor / bancário** (negativação, fraude, consignado, cobrança indevida, repetição em dobro, dano moral) → ler `references/consumo-bancario.md`.
- **Fazenda Pública** (servidor, responsabilidade civil do Estado, remessa necessária, EC 113/2021) → ler `references/fazenda-publica.md`.

---

## Fluxo de Trabalho

1. **Receber o material** (PDF dos autos, peças coladas ou resumo). Se PDF, extrair: pedidos da inicial (enumerados), teses da contestação, provas relevantes com ID, decisões anteriores (tutela, gratuidade, saneamento).
2. **Perguntar o que faltar**, se essencial: data do fato/desembolso (para consectários), se há gratuidade deferida, se há tutela vigente, rito (comum ou JEC), resultado pretendido se o juiz já tiver convicção.
3. **Apresentar o mapa decisório** em formato curto: pedidos × resultado proposto, preliminares/prejudiciais × solução, quantum proposto e critério. Se o juiz já deu a direção ("procedente, dano moral de 5 mil"), seguir direto para a redação, sem pedir validação.
4. **Redigir a sentença completa** conforme a estrutura.
5. **Rodar o checklist** abaixo.
6. **Saída:** `.docx` (ler a skill docx) — Times New Roman 12pt, espaçamento 1,5, margens 3/2 cm, justificado, títulos das seções em negrito, dispositivo com itens numerados, sem proteção por senha. Se o usuário quiser só o texto para colar no PJe, entregar no chat.

## Estilo

- Linguagem técnica, direta, sem adjetivação desnecessária nem citações doutrinárias longas.
- Transcrever trechos de prova apenas quando decisivos, sempre com ID.
- Precedentes: citar súmulas e teses repetitivas/repercussão geral consolidadas. **Nunca inventar número de acórdão, relator ou data.** Se um precedente específico for necessário e não houver certeza, deixar marcado `[VERIFICAR PRECEDENTE]` e avisar o juiz.
- Não reproduzir ementas genéricas em série: um precedente bem escolhido e aplicado ao caso vale mais que cinco ementas (art. 489, §1º, V — precedente invocado deve ter os fundamentos determinantes identificados e ajustados ao caso).

## Checklist de Blindagem (art. 489, §1º, CPC)

- [ ] Todos os pedidos da inicial decididos expressamente (sem citra petita)
- [ ] Nada concedido além ou fora do pedido (arts. 141 e 492)
- [ ] Todas as preliminares e prejudiciais enfrentadas
- [ ] Todas as teses defensivas capazes de infirmar a conclusão enfrentadas (inc. IV)
- [ ] Nenhum conceito jurídico indeterminado sem explicar sua incidência no caso (inc. II)
- [ ] Precedentes aplicados com distinção/aderência explicada (incs. V e VI)
- [ ] Requerimentos de prova pendentes decididos (evitar cerceamento de defesa)
- [ ] Tutela de urgência confirmada, revogada ou ajustada no dispositivo
- [ ] Consectários completos para CADA condenação: índice + termo inicial da correção; taxa + termo inicial dos juros
- [ ] Honorários: percentual, base de cálculo correta, distribuição na sucumbência recíproca, sem compensação (art. 85, §14)
- [ ] Gratuidade: suspensão de exigibilidade registrada
- [ ] Remessa necessária analisada (Fazenda)
- [ ] JEC: sem condenação em custas/honorários em 1º grau, salvo má-fé (art. 55, Lei 9.099/95)
- [ ] Nenhum precedente inventado
