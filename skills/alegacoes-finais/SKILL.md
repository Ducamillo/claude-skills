---
name: alegacoes-finais
description: >
  Use esta skill quando o promotor precisar redigir ALEGAÇÕES FINAIS (memoriais ou orais) em ação penal criminal. Dispara em qualquer menção a "alegações finais", "memoriais", "manifestação final", "encerramento da instrução", "resumo das provas", "pedir condenação ao final", ou quando o usuário indicar que a instrução foi encerrada e precisa da manifestação ministerial conclusiva. Usar tanto para o rito ordinário (memoriais escritos) quanto para o sumaríssimo (debates orais convertidos em escrito). Não usar para denúncias, prisões ou recursos.
---

# Skill: Alegações Finais Ministeriais

## Objetivo

Redigir alegações finais ministeriais com análise das provas produzidas na instrução, sustentação da acusação e pedido fundamentado de condenação (ou eventualmente absolvição, se a prova não sustenta a denúncia).

---

## Estrutura das Alegações Finais

```
EXMO(A). SR(A). DR(A). JUIZ(A) DE DIREITO DA VARA CRIMINAL DA COMARCA DE UBATÃ/BA

Processo nº [número]
Réu: [nome]
Crime: [tipificação]

ALEGAÇÕES FINAIS DO MINISTÉRIO PÚBLICO

O MINISTÉRIO PÚBLICO DO ESTADO DA BAHIA, pelo Promotor de Justiça que esta subscreve, vem apresentar suas alegações finais, na forma do art. 403 do Código de Processo Penal.

I — SÍNTESE DA ACUSAÇÃO
[Resumo da denúncia: fatos imputados e tipificação]

II — DAS PROVAS PRODUZIDAS NA INSTRUÇÃO
[Análise objetiva de cada elemento probatório:]
- Interrogatório do réu: [resumo da versão apresentada + análise de credibilidade]
- Depoimentos das testemunhas de acusação: [síntese + destaque das afirmações relevantes]
- Depoimentos das testemunhas de defesa: [síntese + pontos de contradição com a acusação]
- Prova pericial/documental: [laudo de exame de corpo de delito, perícia de drogas, etc.]

III — DA MATERIALIDADE E AUTORIA
[Demonstrar, com base nas provas acima, que:]
a) O crime ocorreu (materialidade)
b) O réu foi seu autor ou partícipe (autoria)
[Confrontar a tese defensiva com as provas]

IV — DO ENQUADRAMENTO TÍPICO
[Confirmar ou ajustar a tipificação da denúncia]
[Discutir qualificadoras, causas de aumento, concurso de crimes]
[Se houver tese de desclassificação: rebater com fundamento]

V — DAS CIRCUNSTÂNCIAS JUDICIAIS (ART. 59, CP)
[Para orientar a dosimetria — o juiz condena, mas o MP pode sinalizar:]
- Culpabilidade
- Antecedentes (mencionar se há maus antecedentes no processo)
- Conduta social
- Personalidade
- Motivos
- Circunstâncias
- Consequências
- Comportamento da vítima

VI — DAS ATENUANTES E AGRAVANTES (ARTS. 65-67, CP)
[Se houver confissão: mencionar atenuante do art. 65, III, "d"]
[Reincidência: art. 61, I — verificar se há certidão nos autos]

VII — DOS PEDIDOS
Ante todo o exposto, o Ministério Público requer:
a) seja o réu [nome] CONDENADO pela prática do crime previsto no art. [X] do [CP/lei especial];
b) seja fixada pena privativa de liberdade no quantum que o Juízo entender adequado, nos termos do art. 59 do CP;
c) [se cabível] seja o regime inicial de cumprimento fixado em [fechado/semiaberto/aberto];
d) [se não preso] seja o réu condenado ao pagamento das custas processuais.

[Alternativo — pedido de absolvição com fundamento]:
Diante da ausência de provas seguras da autoria, requer-se a absolvição do réu, com fundamento no art. 386, VII, do CPP (in dubio pro reo).

Ubatã/BA, [data].
[Promotor de Justiça]
```

---

## Análise Probatória — Guia

### Interrogatório do réu
- Negação: apontar contradições com provas objetivas
- Confissão parcial: explorar o que foi admitido
- Silêncio: lembrar que não implica culpa — mas as demais provas sustentam a condenação
- Versão inverossímil: confrontar com laudos, testemunhas, circunstâncias do flagrante

### Prova testemunhal
- Testemunhas policiais têm valor probatório pleno (STJ: REsp 1.224.132)
- Contradições menores não desacreditam o testemunho
- Único testemunho pode sustentar condenação se coerente e harmônico

### Prova pericial
- Laudo de exame de corpo de delito: essencial para crimes que deixam vestígios (art. 158, CPP)
- Ausência de laudo: pode ser suprida por prova testemunhal quando impossível a realização (art. 167, CPP)
- Laudo toxicológico definitivo: essencial em tráfico — verificar se está nos autos

### Crimes sem vítima direta (tráfico, porte de arma)
- Flagrante é a principal prova — explorar circunstâncias da abordagem
- Quantidade de droga, embalagem, dinheiro trocado, ausência de uso pessoal

---

## Teses Defensivas Comuns — Como Rebater

| Tese da defesa | Contraponto ministerial |
|---|---|
| Negativa de autoria | Confrontar com prova direta (flagrante, reconhecimento, laudo) |
| Uso pessoal (tráfico) | Art. 28 × Art. 33: quantidade, embalagem, petrechos, local, ausência de usuário habitual |
| Legítima defesa | Verificar: agressão injusta + atual/iminente + moderação + animus defendendi |
| Atipicidade (insignificância) | Listar os 4 vetores do STF: mínima ofensividade, ausência de periculosidade, reduzido grau de reprovabilidade, inexpressividade da lesão |
| Desclassificação (ex: roubo → furto) | Provar o elemento diferenciador (grave ameaça / violência) com prova oral ou física |
| Coação irresistível | Extremamente difícil de provar — questionar a irresistibilidade |
| Arrependimento eficaz | Verificar se o resultado foi impedido de fato pelo agente |

---

## Checklist

- [ ] Instrução encerrada — todas as oitivas realizadas
- [ ] Laudo definitivo nos autos (quando exigido)
- [ ] Análise de cada prova, sem omitir as desfavoráveis
- [ ] Enfrentamento da tese defensiva
- [ ] Pedido expresso de condenação com base legal
- [ ] Sem jurisprudência inventada

---

## Formato de Saída

- `.docx` — Times New Roman 12pt, 1,5 espaço, margens 3/2cm, justificado
- Extensão típica: 5–15 páginas dependendo da complexidade
- Para crimes simples (furto, lesão): estrutura mais enxuta
- Para tráfico, homicídio, crimes sexuais: análise mais aprofundada
