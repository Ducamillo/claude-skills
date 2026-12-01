---
name: analise-peticao-procuracao
description: >
  Use esta skill sempre que o juiz precisar analisar uma petição inicial e/ou verificar a regularidade de uma procuração acostada aos autos. Dispara em qualquer menção a "analisar petição inicial", "verificar procuração", "regularidade da procuração", "vício de representação", "assinatura eletrônica na procuração", "ZapSign", "procuração irregular", "requisitos do art. 319", "defeito formal da inicial", "representação processual", ou quando o usuário anexar um PDF de processo e pedir análise processual, verificação formal ou relatório de admissibilidade. Também usar quando houver dúvida sobre validade de assinatura eletrônica simples (sem ICP-Brasil) em procuração para fins judiciais.
---

# Skill: Análise de Petição Inicial e Verificação de Procuração

## Objetivo

Produzir relatório estruturado que verifica: (1) o preenchimento dos requisitos formais da petição inicial (art. 319 do CPC) e (2) a regularidade jurídica da procuração, com ênfase no tipo de assinatura e sua validade para fins processuais, apontando vícios e fundamentos legais para decisão saneadora.

---

## Fluxo de Execução

1. **Ler o PDF** — extrair dados do processo, da petição inicial e da procuração
2. **Verificar petição inicial** — art. 319 do CPC (itens I a VII) + tutela de urgência + gratuidade
3. **Verificar procuração** — requisitos formais + classificação do tipo de assinatura + validade processual
4. **Concluir** — listar vícios, recomendar providências, indicar fundamento para decisão

---

## PARTE 1 — Petição Inicial (art. 319 do CPC)

Para cada requisito, indicar: ✅ atendido | ⚠️ parcialmente atendido | ❌ ausente/irregular.

| # | Requisito | Dispositivo | O que verificar |
|---|-----------|-------------|-----------------|
| 1 | Juízo | art. 319, I | Endereçamento correto; juízo competente indicado |
| 2 | Qualificação das partes | art. 319, II | Nome, estado civil, profissão, CPF/CNPJ, endereço do autor e do réu |
| 3 | Fato e fundamentos jurídicos | art. 319, III | Causa de pedir remota (fatos) e próxima (fundamentos jurídicos) |
| 4 | Pedido com especificações | art. 319, IV | Pedidos certos, determinados e individualizados |
| 5 | Valor da causa | art. 319, V | Valor atribuído, compatível com os pedidos |
| 6 | Meios de prova | art. 319, VI | Indicação dos meios de prova pretendidos |
| 7 | Opção por audiência de conciliação | art. 319, VII | Manifestação expressa de interesse ou desinteresse |
| 8 | Tutela de urgência (se requerida) | art. 300, CPC | Probabilidade do direito + perigo de dano demonstrados |
| 9 | Gratuidade de justiça (se requerida) | arts. 98–99, CPC | Declaração de hipossuficiência presente |

---

## PARTE 2 — Procuração

### 2.1 Requisitos Formais

| Item | O que verificar |
|------|-----------------|
| Identificação do outorgante | Nome completo + CPF |
| Identificação do outorgado | Nome + CPF + número OAB |
| Poderes ad judicia | Cláusula "ad judicia et extra" ou equivalente |
| Poderes especiais (art. 105, § único, CPC) | Receber citação, confessar, reconhecer procedência, transigir, desistir, renunciar, receber/dar quitação, firmar compromisso, declarar hipossuficiência — indicar quais constam |
| Data e local | Presença de data e local de assinatura |
| Vinculação | Se faz referência ao processo ou é procuração geral para o foro |

### 2.2 Classificação do Tipo de Assinatura — Critério Central

Identificar a modalidade de assinatura e classificar conforme a tabela abaixo:

---

#### ✅ MODALIDADE REGULAR — Assinatura Física (Manuscrita)

- Válida para fins processuais (art. 105 do CPC)
- Verificar se há reconhecimento de firma, quando exigível

---

#### ✅ MODALIDADE REGULAR — Assinatura Eletrônica Qualificada com Certificado ICP-Brasil

- Válida para fins processuais eletrônicos
- Fundamentos:
  - Art. 10, §1º, da **MP nº 2.200-2/2001**: documentos assinados com certificado ICP-Brasil presumem-se verdadeiros
  - Art. 1º, §2º, III, "a", da **Lei nº 11.419/2006**: define como assinatura eletrônica válida para fins processuais aquela baseada em certificado digital de Autoridade Certificadora credenciada (ICP-Brasil)
  - Art. 4º, III, da **Lei nº 14.063/2020**: assinatura eletrônica qualificada — nível máximo de segurança, exigido para atos com entes públicos em geral

---

#### ❌ MODALIDADE IRREGULAR — Assinatura Eletrônica Simples ou Avançada SEM Certificado ICP-Brasil

**Plataformas que geram assinatura simples (sem ICP):** ZapSign, DocuSign (plano básico), ClickSign (sem token ICP), D4Sign (sem certificado A1/A3), Autentique, entre outras.

**Por que é irregular para procuração judicial:**

1. O art. 1º, §2º, III, "a", da **Lei nº 11.419/2006** exige, para a prática de atos processuais eletrônicos, assinatura baseada em certificado digital ICP-Brasil — a lei não admite equivalência com plataformas de assinatura simples.

2. O art. 10, §2º, da **MP nº 2.200-2/2001** ressalva que assinaturas eletrônicas por meios distintos da ICP-Brasil somente têm eficácia se as partes assim convencionarem — o Juízo (destinatário do ato processual) não convencionou aceitar esse formato para mandatos judiciais.

3. A **Lei nº 14.063/2020** classifica as assinaturas em simples (art. 4º, I), avançada (art. 4º, II) e qualificada (art. 4º, III); para interações com entes públicos exige, em regra, assinatura avançada ou qualificada — plataformas de assinatura simples não atendem a este padrão mínimo para atos processuais.

4. A **Resolução CNJ nº 345/2020**, invocada frequentemente para o Juízo 100% Digital, remete expressamente às exigências de autenticidade da Lei nº 11.419/2006 (art. 7º), reforçando a necessidade de certificação ICP-Brasil.

**Importante:** a mera conveniência da assinatura digital simples entre privados não supre a exigência processual — o vício é de representação, não de forma documental.

---

### 2.3 Fundamentos para a Decisão Saneadora

Se verificada procuração com assinatura eletrônica simples sem ICP-Brasil:

```
Fundamentos da decisão:
- Art. 76 do CPC (vício de representação — determinação de saneamento)
- Art. 321 do CPC (prazo para emenda/regularização)
- Art. 1º, §2º, III, "a", da Lei nº 11.419/2006
- Art. 10, caput e §2º, da MP nº 2.200-2/2001
- Arts. 4º e 5º da Lei nº 14.063/2020
- Resolução CNJ nº 345/2020, art. 7º

Prazo sugerido: 5 (cinco) dias
Consequência do não cumprimento: extinção sem resolução do mérito (art. 485, IV, CPC)
Efeito imediato: sobrestamento da tutela de urgência até regularização
```

**Nova procuração deverá ser:**
- Assinatura física com firma reconhecida em cartório; **ou**
- Assinatura eletrônica qualificada com certificado digital emitido por Autoridade Certificadora credenciada pela ICP-Brasil (token A1 ou A3)

---

## PARTE 3 — Estrutura do Relatório de Saída

```
RELATÓRIO DE ANÁLISE PROCESSUAL
Processo nº [número] — [classe]
Autor: [nome] | Réu: [nome]

══════════════════════════════════════════
PETIÇÃO INICIAL — ART. 319 DO CPC
══════════════════════════════════════════
✅/⚠️/❌ [requisito]: [observação]
...
Síntese: [regular / com ressalvas / irregular]

══════════════════════════════════════════
PROCURAÇÃO
══════════════════════════════════════════
Tipo de assinatura: [física / eletrônica qualificada ICP / eletrônica simples sem ICP]
Plataforma: [nome, se identificável]
Certificado ICP-Brasil: SIM / NÃO
Poderes ad judicia: SIM / NÃO
Poderes especiais presentes: [listar]
Poderes especiais ausentes: [listar]

✅/⚠️/❌ [item]: [observação]
...

══════════════════════════════════════════
VÍCIOS IDENTIFICADOS
══════════════════════════════════════════
1. [descrever objetivamente]
2. ...

══════════════════════════════════════════
RECOMENDAÇÕES E FUNDAMENTO PARA DECISÃO
══════════════════════════════════════════
[Providência sugerida + prazo + dispositivos legais + impacto sobre tutela de urgência]
```

---

## Checklist Final

- [ ] Identificar número do processo, classe, partes e valor da causa
- [ ] Verificar todos os 9 itens da petição inicial
- [ ] Identificar a plataforma/modalidade de assinatura da procuração
- [ ] Classificar a assinatura (física / ICP-Brasil / simples sem ICP)
- [ ] Verificar poderes especiais do art. 105, parágrafo único, do CPC
- [ ] Listar objetivamente todos os vícios encontrados
- [ ] Indicar fundamentos legais precisos para a decisão
- [ ] Se houver tutela de urgência pendente: recomendar sobrestamento até regularização
- [ ] **Não inventar citações jurisprudenciais** — fundamentar apenas nos dispositivos legais listados

---

## Formato de Saída

- Relatório em `.docx` — Times New Roman 12pt, espaçamento 1,5, A4, margens 3/2cm, justificado
- Ou resposta estruturada no chat, conforme a solicitação
- Linguagem técnica, objetiva, sem redundâncias
