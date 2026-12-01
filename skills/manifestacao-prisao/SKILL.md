---
name: manifestacao-prisao
description: >
  Use esta skill quando o promotor precisar redigir MANIFESTAÇÃO MINISTERIAL sobre prisão preventiva, prisão em flagrante, relaxamento de prisão, habeas corpus, ou liberdade provisória. Dispara em qualquer menção a "parecer sobre flagrante", "manifestar sobre HC", "pedir preventiva", "opinar pela manutenção da prisão", "relaxamento", "liberdade provisória", "audiência de custódia", "conversão do flagrante", ou quando o usuário descrever situação de preso e pedir posição do MP. Também usar quando houver pedido de revogação de preventiva pela defesa. Não usar para sentenças, denúncias ou recursos.
---

# Skill: Manifestação Ministerial — Prisão (Flagrante / Preventiva / HC)

## Objetivo

Redigir manifestações ministeriais tecnicamente sólidas sobre a legalidade do flagrante, a necessidade/desnecessidade de preventiva, e pareceres em habeas corpus, com fundamentação nos arts. 312-316 do CPP e jurisprudência consolidada dos Tribunais Superiores.

---

## Tipos de Manifestação e Estrutura Específica

### 1. Audiência de Custódia — Conversão do Flagrante

```
MM. Juízo,

O Ministério Público, analisando o auto de prisão em flagrante de [nome], manifesta-se nos seguintes termos:

I — DA LEGALIDADE DO FLAGRANTE
[Verificar: situação de flagrância (art. 302, CPP), formalidades do auto, leitura de direitos]

II — DA MEDIDA CAUTELAR CABÍVEL
[Opção A — Preventiva]: Presentes os requisitos do art. 312 do CPP — [indicar: prova da existência do crime + indício de autoria + fundamento: garantia da ordem pública / conveniência da instrução / aplicação da lei penal] — requer-se a CONVERSÃO EM PREVENTIVA.

[Opção B — Medidas alternativas]: Ausentes os requisitos para a preventiva, o MP não se opõe à concessão de liberdade provisória, podendo o Juízo cominar medidas cautelares alternativas (art. 319, CPP).

[Opção C — Relaxamento]: Verificada ilegalidade formal no auto [descrever], requer-se o RELAXAMENTO do flagrante.

III — DOS PEDIDOS
[Formalizar o pedido de acordo com a opção acima]

Ubatã/BA, [data].
[Promotor]
```

---

### 2. Pedido Autônomo de Prisão Preventiva (Decretação/Manutenção)

```
MM. Juízo,

O Ministério Público, com base no art. 311 do Código de Processo Penal, requer a DECRETAÇÃO/MANUTENÇÃO DA PRISÃO PREVENTIVA de [nome], pelos fundamentos a seguir:

I — FUMUS COMMISSI DELICTI
[Descrever a prova da materialidade + indícios de autoria — APF, laudos, testemunhos]

II — PERICULUM LIBERTATIS — FUNDAMENTO(S) DO ART. 312, CPP
[Selecionar e fundamentar nos fatos concretos:]

□ Garantia da ordem pública:
   → Gravidade concreta da conduta (não abstrata)
   → Periculosidade demonstrada por conduta narrada
   → Risco de reiteração: histórico criminal, reincidência, modus operandi

□ Conveniência da instrução criminal:
   → Risco de ameaça/intimidação de testemunhas (citar fatos concretos)
   → Risco de destruição de provas

□ Assegurar aplicação da lei penal:
   → Risco concreto de fuga (sem residência fixa, antecedentes de evasão, passaporte, vínculos fracos)

III — INADEQUAÇÃO DAS MEDIDAS ALTERNATIVAS (ART. 319, CPP)
[Demonstrar que as cautelares do art. 319 são insuficientes para o caso concreto]

IV — PEDIDO
Ante o exposto, requer-se a DECRETAÇÃO/MANUTENÇÃO da prisão preventiva de [nome].

Ubatã/BA, [data].
```

---

### 3. Parecer em Habeas Corpus (Writ da Defesa)

```
MM. Juízo / Egrégio Tribunal,

O Ministério Público, intimado para se manifestar no HC nº [número], impetrado em favor de [nome], manifesta-se pelo INDEFERIMENTO/CONCESSÃO da ordem, pelos fundamentos a seguir:

I — SÍNTESE DO PEDIDO DEFENSIVO
[Resumir a tese do impetrante]

II — DA ILEGALIDADE APONTADA — ANÁLISE
[Enfrentar cada argumento da defesa — não ignorar nenhum]

III — DO POSICIONAMENTO MINISTERIAL
[Opção A — Pelo indeferimento]:
A ordem deve ser denegada. [Fundamentar: ausência dos requisitos, legalidade da prisão, fundamentos concretos da cautelar ainda presentes]

[Opção B — Pela concessão]:
Verificada constrangimento ilegal — [indicar: excesso de prazo, ausência de fundamentação, fato descrito não é crime] — o MP opina pela CONCESSÃO da ordem.

IV — CONCLUSÃO
[Formalizar posição]

Ubatã/BA, [data].
```

---

## Fundamentação Jurídica — Referência Rápida

### Requisitos da Preventiva (art. 312, CPP — após Lei 13.964/19)
- **Fumus commissi delicti**: prova da existência do crime + indício suficiente de autoria
- **Periculum libertatis** (ao menos um):
  - Garantia da ordem pública
  - Garantia da ordem econômica
  - Conveniência da instrução criminal
  - Assegurar a aplicação da lei penal
- **Vedação**: motivação abstrata — é ilegal decretar preventiva apenas pela **gravidade em abstrato** do delito (STF, HC 186.127; STJ, Súmula 697)

### Crimes que **não admitem** preventiva (art. 313, CPP)
- Crimes culposos
- Crimes com pena máxima ≤ 4 anos (salvo violência doméstica e reincidente)
- Crimes com pena máxima ≤ 4 anos + réu primário + bons antecedentes (regra geral)

### Exceção — Violência Doméstica
- Art. 313, III, CPP: preventiva cabível independentemente da pena para descumprir medidas protetivas
- Art. 20, Lei 11.340/06: preventiva em qualquer fase do IP ou da ação penal

### Prazo razoável — Excesso de Prazo (para HC)
- Rito ordinário: instrução deve encerrar em 60 dias (art. 400, CPP) — tolerância com complexidade
- STJ tem construído que a demora injustificada impõe relaxamento
- Verificar se há complexidade objetiva ou inércia do aparelho judicial

---

## Checklist

- [ ] Identificar se é audiência de custódia, pedido autônomo ou HC
- [ ] Verificar os requisitos do art. 312 com fatos **concretos** (não abstratos)
- [ ] Verificar se o crime admite preventiva (art. 313)
- [ ] Em HC: enfrentar todos os argumentos da defesa
- [ ] Não mencionar jurisprudência sem ter certeza do precedente

---

## Formato de Saída

- `.docx` — Times New Roman 12pt, 1,5 espaço, margens 3/2cm, justificado
- Manifestação objetiva: sem excessos narrativos
- Títulos em negrito, numerados com algarismos romanos
