---
name: recurso-ministerial
description: >
  Use esta skill quando o promotor precisar interpor ou contra-arrazoar RECURSOS criminais: apelação, recurso em sentido estrito (RESE), recurso especial (REsp), recurso ordinário, ou embargos de declaração. Dispara em qualquer menção a "apelar", "recorrer", "contrarrazões do MP", "recurso contra absolvição", "recorrer da dosimetria", "RESE", "contra-arrazoar apelação", ou quando o usuário descrever sentença ou decisão com a qual o MP está inconformado. Também usar quando a defesa recorrer e o MP precisar responder. Não usar para denúncias, alegações finais ou manifestações sobre prisão.
---

# Skill: Recursos Ministeriais — Vara Criminal de Ubatã/BA

## Objetivo

Redigir recursos e contrarrazões ministeriais com precisão técnica, atacando o ponto específico da decisão recorrida e fundamentando com base na lei e na jurisprudência consolidada.

---

## Tipos de Recurso e Cabimento

| Recurso | Cabimento | Prazo | Tribunal |
|---|---|---|---|
| Apelação (art. 593, CPP) | Sentença definitiva (condenatória ou absolutória) | 5 dias | TJBA |
| RESE (art. 581, CPP) | Decisões interlocutórias (rejeição de denúncia, extinção de punibilidade, liberdade provisória) | 5 dias | TJBA |
| Embargos de declaração | Omissão, obscuridade, contradição, erro material | 2 dias | Mesmo juízo |
| Recurso de ofício | Absolvição sumária no Júri, EPPI, etc. | Automático | TJBA |

---

## Estrutura — Apelação Ministerial (contra absolvição ou dosimetria)

```
EXCELENTÍSSIMO(A) SENHOR(A) DOUTOR(A) JUIZ(A) DE DIREITO DA VARA CRIMINAL DA COMARCA DE UBATÃ/BA

Processo nº [número]
Réu: [nome]
Crime: [tipificação]

RECURSO DE APELAÇÃO — MINISTÉRIO PÚBLICO

O MINISTÉRIO PÚBLICO DO ESTADO DA BAHIA, com fulcro no art. 593, I (ou II), do Código de Processo Penal, vem, tempestivamente, interpor

RECURSO DE APELAÇÃO

contra a sentença proferida em [data], que [absolveu o réu / fixou pena aquém do mínimo / desclassificou o crime], pelos fundamentos a seguir:

I — DA TEMPESTIVIDADE
[Confirmar que está dentro do prazo de 5 dias da publicação/intimação]

II — DA SENTENÇA RECORRIDA — SÍNTESE
[Resumo objetivo do que decidiu o Juízo — sem citar nominalmente o colega juiz com crítica pessoal]

III — DAS RAZÕES DO RECURSO

[Tese 1 — atacar o fundamento central da sentença]:
A sentença incorreu em [erro in judicando / violação legal] ao [descrever o erro específico].
[Fundamentar com: norma violada + análise das provas que a sentença ignorou ou interpretou mal]

[Tese 2 — se houver]:
[Mesmo padrão]

IV — DO PEDIDO
Ante o exposto, o Ministério Público requer seja o presente recurso conhecido e provido, para que o Egrégio Tribunal de Justiça do Estado da Bahia:
a) [condene o réu nos termos da denúncia] / [reajuste a pena nos termos da lei] / [desclassifique para crime mais grave]

Ubatã/BA, [data].
[Promotor de Justiça]
```

---

## Estrutura — Contrarrazões do MP (contra apelação da defesa)

```
[Cabeçalho padrão]

CONTRARRAZÕES DO MINISTÉRIO PÚBLICO

O MINISTÉRIO PÚBLICO (...), intimado das razões de apelação apresentadas pela defesa de [nome], vem oferecer suas CONTRARRAZÕES, requerendo o desprovimento do recurso.

I — SÍNTESE DAS RAZÕES DEFENSIVAS
[Resumir cada tese da defesa — não omitir nenhuma]

II — DAS CONTRARRAZÕES

[Tese defensiva 1]:
[Refutar com fundamento normativo e análise probatória]

[Tese defensiva 2]:
[Idem]

III — DO PEDIDO
Requer-se seja o recurso defensivo DESPROVIDO, mantendo-se a sentença condenatória em todos os seus termos.

Ubatã/BA, [data].
```

---

## Estrutura — RESE (contra rejeição de denúncia ou extinção de punibilidade)

```
[Cabeçalho]

RECURSO EM SENTIDO ESTRITO

O MINISTÉRIO PÚBLICO (...), com fulcro no art. 581, [inciso], do CPP, interpõe RESE contra a decisão que [rejeitou a denúncia / declarou extinta a punibilidade / concedeu liberdade provisória], pelos seguintes fundamentos:

I — CABIMENTO E TEMPESTIVIDADE
Art. 581, [inciso], CPP — prazo de 5 dias.

II — DA DECISÃO RECORRIDA
[Síntese]

III — DOS FUNDAMENTOS DO RECURSO
[Atacar o erro específico da decisão — rejeição indevida, prescrição mal calculada, etc.]

IV — DO PEDIDO
Reforma da decisão recorrida para [receber a denúncia / reconhecer a não extinção da punibilidade].
```

---

## Motivos Comuns de Recurso Ministerial

### Contra absolvição
- Prova suficiente para condenação ignorada pelo Juízo
- Erro na valoração do flagrante
- Aplicação indevida do in dubio pro reo quando há prova direta

### Contra dosimetria
- Pena fixada abaixo do mínimo legal sem fundamento válido
- Bis in idem na dosimetria (mesma circunstância usada na 1ª e 2ª fase)
- Reconhecimento indevido de atenuante
- Regime mais brando que o exigido pelo critério legal

### Contra desclassificação
- Roubo desclassificado para furto: ausência de análise da grave ameaça
- Tráfico desclassificado para uso pessoal: critérios do art. 28, §2º mal aplicados
- Homicídio doloso desclassificado para culposo: dolo eventual × culpa consciente

### Contra extinção de punibilidade por prescrição
- Cálculo da prescrição com base errada (pena in abstracto vs. in concreto)
- Não contagem das causas suspensivas
- Erro no dies a quo

---

## Checklist

- [ ] Verificar prazo (5 dias da intimação pessoal do MP)
- [ ] Identificar o fundamento legal do recurso (art. 593, I/II/III ou art. 581)
- [ ] Atacar ponto específico — não refazer toda a instrução
- [ ] Não citar jurisprudência sem certeza do precedente
- [ ] Pedido claro de reforma ou desprovimento

---

## Formato de Saída

- `.docx` — Times New Roman 12pt, 1,5 espaço, margens 3/2cm, justificado
- Extensão: objetiva — 3 a 10 páginas
- Evitar repetição de fatos já narrados na sentença
