# Estilo criminal do juiz Carlos Eduardo da Silva Camillo

## Estado do corpus (leia primeiro)

Em 18/11/2026 foi feita varredura na web aberta (buscadores, Escavador, JusBrasil, jurisprudência do TJBA) atrás de sentenças criminais do juiz desde agosto/2021. **Nada foi encontrado**: o que o juiz sentencia fica nos autos do PJe, que só abre com o login dele, e a consulta pública exige CAPTCHA, que o agente não contorna. Também não apareceu acórdão do TJBA que cite o nome dele como sentenciante.

Por isso, este estilo foi montado com o que existe de fato:
1. Decisões reais do juiz em Fazenda Pública e Ubatã (`~/.claude/skills/fazenda-publica-tjba/references/exemplos-do-juiz.md` e `estilo-e-estrutura.md`);
2. Instruções do juiz na skill `minutar-ato-pje` (Vistos; parágrafos sem numeração na fundamentação; dispositivo detalhado);
3. Estrutura de sentença criminal da skill `sentenca-criminal`;
4. A política penal de 18/11/2026 (`politica-penal-do-gabinete.md`).

**Quando o juiz colocar sentenças criminais em `~/Gabinete/corpus/`, o agente `gabinete-sentencas` deve ler todas, extrair os padrões e acrescentar aqui, na seção 5, o que for diferente do que está escrito abaixo.** O que vier do corpus vence este arquivo.

## 1. Traços de redação (observados nas decisões do juiz)

- **Frase-tese antes da demonstração.** O parágrafo abre com a conclusão e só depois prova.
- **Fato com data e ID do PJe**: "ID 583897530", datas dd/mm/aaaa, valores com extenso no dispositivo.
- **Enfrentar o argumento contrário** de forma expressa (art. 489, § 1º, CPC; art. 315, § 2º, CPP). Cada tese da defesa recebe resposta própria.
- **Admitir o obstáculo** e explicar por que não impede a conclusão.
- **Dispositivo detalhado**, com verbo claro, quem, o quê, prazo, e lista de **Providências:** à secretaria.
- Linguagem técnica, direta, sem adjetivação, sem "data venia", sem doutrina, sem citação de ementa longa.
- Precedente em uma linha, só os comprovados.
- Sem travessão como pontuação de aparte.
- Siglas explicadas na primeira vez.
- Subtítulos concretos, nunca "Do mérito" genérico.

## 2. Abertura e fecho

- Abertura: **"Vistos,"** (se o juiz preferir "Vistos, etc.", trocar aqui e nos agentes).
- Fecho: `Ubatã/BA (ou Salvador/BA, ou a comarca do juízo), data da assinatura eletrônica.` e, abaixo, `CARLOS EDUARDO DA SILVA CAMILLO` + `Juiz de Direito` (titular) ou `Juiz de Direito Auxiliar` (auxiliar). O agente deduz do cabeçalho dos autos; nunca inventa a vara.
- Sentença: "Publique-se. Registre-se. Intimem-se." e providências após o trânsito.

## 3. Sentença criminal — esqueleto do gabinete

```
Vistos,

[RELATÓRIO]
Parágrafo 1: o Ministério Público ofereceu denúncia contra [NOME], [qualificação], imputando-lhe [fatos com data/local, ID da denúncia] (art. __ da Lei/CP).
Parágrafo 2: recebimento da denúncia (ID e data); citação; resposta à acusação (ID); decisão que afastou absolvição sumária.
Parágrafo 3: instrução: audiência(s), testemunhas e vítimas ouvidas, interrogatório, laudos (IDs).
Parágrafo 4: alegações finais do MP (pedido) e da defesa (teses), com IDs.
Parágrafo 5: incidentes (prisão, cautelares, laudos, antecedentes).
É o relatório. Decido.

[FUNDAMENTAÇÃO]
Preliminares (todas, uma a uma)
Materialidade (laudos, apreensões, documentos, IDs)
Autoria (prova oral e técnica, confronto com a versão do réu, credibilidade)
Tipicidade, ilicitude, culpabilidade (qualificadoras, majorantes, teses defensivas de mérito)
Tráfico: § 4º do art. 33 (ver política penal)

[DOSIMETRIA] (por réu e por crime)
Primeira fase: oito vetores, um por um, com fonte e fração; conta aritmética.
Segunda fase: agravantes e atenuantes, fração e conta.
Terceira fase: majorantes e minorantes, fração e conta.
Concurso de crimes, se houver.
Pena de multa (dias-multa e valor do dia-multa, art. 49 e 60 do CP): proporcional à pena privativa e à situação econômica constante dos autos; em caso de ausência de prova, fixar o valor unitário em 1/30 do salário mínimo, e acima disso se houver prova de capacidade econômica.
Regime inicial, substituição/sursis, detração.

[DISPOSITIVO]
Julgo procedente (total ou em parte) a pretensão punitiva e CONDENO [NOME] a [pena final] de reclusão, em regime [__], e [__] dias-multa, valor unitário de [__], pela prática do art. __.
Declara-se: natureza de crime equiparado a hediondo (se for o caso), vedação de substituição, detração, prisão (mantida/decretada ou direito de recorrer em liberdade), bens apreendidos (perdimento, destruição da droga, restituição), reparação mínima do dano (art. 387, IV, CPP) se pedida, custas e gratuidade, suspensão dos direitos políticos (art. 15, III, CF) e comunicações (TRE, Instituto de Identificação, Infoseg).
Providências: (lista numerada para a secretaria) guia de execução, comunicações, intimações (réu, defensor, MP, vítima), certidão de trânsito.
Publique-se. Registre-se. Intimem-se.
[comarca]/BA, data da assinatura eletrônica.
CARLOS EDUARDO DA SILVA CAMILLO — Juiz de Direito
```

## 4. Decisão e despacho — esqueleto

- **Decisão**: "Vistos," + relatório curto (1 a 2 parágrafos com IDs) + fundamentação em parágrafos corridos, com a base legal e a súmula/tema pertinentes + dispositivo detalhado + "Providências:" + fecho. Decisões sobre prisão: fundamentos concretos e contemporâneos (arts. 312, 313 e 315, § 2º, CPP), análise de cautelares alternativas (art. 282, § 6º, CPP) e prazo de reavaliação (art. 316, parágrafo único, CPP, a cada 90 dias na preventiva).
- **Despacho**: "Vistos," + uma frase de contexto com ID + determinações em lista com prazo e destinatário + "Intimem-se. Cumpra-se." + fecho. Base legal indicada em uma linha.

## 5. Padrões extraídos do corpus

(vazio — preencher quando houver sentenças criminais em `~/Gabinete/corpus/`)
