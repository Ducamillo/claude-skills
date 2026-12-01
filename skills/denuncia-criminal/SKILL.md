---
name: denuncia-criminal
description: >
  Use esta skill sempre que o promotor precisar redigir uma DENÚNCIA CRIMINAL. Dispara em qualquer menção a "denúncia", "oferecer denúncia", "peça acusatória", "flagrante", "indiciado", "tipificar conduta", ou quando o usuário descrever fatos criminosos e pedir para redigir a acusação formal. Também usar quando houver menção a inquérito policial, boletim de ocorrência como base para acusação, ou qualquer pedido de início da ação penal pelo MP. Não usar para sentenças, habeas corpus ou recursos.
---

# Skill: Denúncia Criminal — MP Vara Criminal de Ubatã/BA

## Objetivo

Redigir denúncias criminais tecnicamente precisas, com narrativa fática clara, enquadramento legal correto e pedido de condenação, no padrão do Ministério Público do Estado da Bahia (MPBA).

---

## Estrutura Obrigatória da Denúncia

```
EXCELENTÍSSIMO(A) SENHOR(A) DOUTOR(A) JUIZ(A) DE DIREITO DA VARA CRIMINAL DA COMARCA DE UBATÃ/BA

[CABEÇALHO — identificar promotor, comarca, autos]

O MINISTÉRIO PÚBLICO DO ESTADO DA BAHIA, pelo Promotor de Justiça que esta subscreve, com fulcro no art. 129, I, da Constituição Federal, e art. 24 do Código de Processo Penal, vem, respeitosamente, oferecer

DENÚNCIA

contra [NOME COMPLETO], [qualificação completa: filiação, RG, CPF, endereço, profissão, naturalidade], pelos fatos a seguir expostos:

I — DOS FATOS
[Narrativa fática objetiva, cronológica, com descrição das condutas imputadas]

II — DA TIPIFICAÇÃO
[Enquadramento legal: artigo, inciso, parágrafo, qualificadoras, causas de aumento, concurso]

III — DA AUTORIA E MATERIALIDADE
[Indicar provas: auto de prisão em flagrante, BO, laudos, testemunhos]

IV — DOS PEDIDOS
Ante o exposto, o Ministério Público requer:
a) o recebimento da presente denúncia;
b) a citação do denunciado para responder à acusação;
c) ao final, a CONDENAÇÃO do denunciado nas penas do(s) art(s). [X] do Código Penal / Lei nº [X];
d) a intimação das testemunhas abaixo arroladas na data da audiência de instrução.

ROL DE TESTEMUNHAS:
[listar, máximo 8 para o rito ordinário, 5 para o sumaríssimo]

Ubatã/BA, [data].

[Assinatura — Promotor de Justiça]
```

---

## Diretrizes de Redação

### Narrativa fática (item I)
- Redigir em **terceira pessoa**, voz ativa
- Incluir: **data, hora, local, vítima(s), denunciado(s), conduta, resultado**
- Usar linguagem técnica mas acessível — sem florear, sem redundância
- Crimes plurissubjetivos: narrar a participação de cada agente
- Crime continuado ou permanente: descrever o período e a habitualidade

### Tipificação (item II)
- Indicar **artigo + inciso + parágrafo** com precisão
- Se houver qualificadora: fundamentar nos fatos narrados no item I
- Concurso material (art. 69 CP): listar cada crime separadamente
- Concurso formal (art. 70 CP): indicar explicitamente
- Crime continuado (art. 71 CP): apontar condições de tempo, lugar e modo

### Crimes frequentes em Ubatã — enquadramento rápido

| Crime | Artigo Principal | Observação |
|---|---|---|
| Tráfico de drogas | Art. 33, Lei 11.343/06 | Verificar §4º (privilégio) |
| Associação para o tráfico | Art. 35, Lei 11.343/06 | Mínimo 2 agentes, estabilidade |
| Roubo simples | Art. 157, CP | |
| Roubo majorado | Art. 157, §2º, CP | Arma, concurso, restrição |
| Roubo com resultado lesão grave/morte | Art. 157, §3º, CP | |
| Homicídio doloso simples | Art. 121, CP | Júri |
| Homicídio qualificado | Art. 121, §2º, CP | Júri — descrever qualificadora |
| Lesão corporal (VD) | Art. 129, §9º, CP | Ação pública incondicionada |
| Ameaça (VD) | Art. 147, CP | Ação pública condicionada — verificar representação |
| Furto simples | Art. 155, CP | Verificar princípio da insignificância |
| Porte ilegal de arma | Art. 14 ou 16, Lei 10.826/03 | Verificar se registrada/municiada |
| Violação de domicílio | Art. 150, CP | |
| Receptação | Art. 180, CP | Dolosa ou culposa |
| Embriaguez ao volante | Art. 306, CTB | Exigir teste de bafômetro ou prova alternativa |
| Estelionato | Art. 171, CP | |

### Violência doméstica — regras especiais
- Mencionar Lei Maria da Penha (Lei 11.340/06) no enquadramento
- Verificar: **relação de afeto ou parentesco** + **âmbito doméstico/familiar**
- Ação penal **pública incondicionada** para lesão corporal (Súmula 542 STJ)
- Para ameaça: verificar se houve **retratação válida** antes do recebimento

---

## Checklist antes de entregar

- [ ] Denunciado(s) qualificado(s) completamente
- [ ] Fatos narrados com data, hora, local, conduta e resultado
- [ ] Tipo penal com artigo, inciso e parágrafo corretos
- [ ] Qualificadoras ou causas de aumento fundamentadas nos fatos
- [ ] Rol de testemunhas dentro do limite legal
- [ ] Pedido de recebimento, citação e condenação
- [ ] Sem citações jurisprudenciais inventadas

---

## Formato de Saída

- Arquivo `.docx` via Node.js + biblioteca `docx`
- Fonte: Times New Roman 12pt
- Espaçamento: 1,5 linha
- Margens: superior/esquerda 3cm, inferior/direita 2cm
- Alinhamento: justificado
- Parágrafo inicial sem recuo
- Cabeçalho em negrito e centralizado
- Numeração de páginas: rodapé centralizado

---

## Notas de Uso

- Se o usuário fornecer apenas o BO ou APF: **extrair os fatos relevantes** e perguntar se há qualificadoras a imputar
- Se o denunciado for reincidente ou já estiver preso preventivamente: mencionar no item III para eventual repercussão na pena-base futura
- Não inventar dados: deixar `[PREENCHER]` onde faltar informação essencial
- Para crimes com múltiplos denunciados: criar seção de fatos com narrativa individual de cada um
