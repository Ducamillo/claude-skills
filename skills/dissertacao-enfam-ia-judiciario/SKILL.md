---
name: dissertacao-enfam-ia-judiciario
description: Use SEMPRE que o usuário pedir para redigir, expandir, revisar, estruturar ou consolidar capítulos, seções, parágrafos, sumário, referencial teórico ou produto final da dissertação do Mestrado Profissional da ENFAM sobre agentes de IA em secretarias de varas (PJe/TJBA). Dispara em menções a "dissertação", "ENFAM", "mestrado", "capítulo", "referencial teórico", "minha pesquisa", "produto final", "diretriz para o judiciário", "resolução sobre IA no judiciário", "agentes de IA nas secretarias", "PJe + IA", "TJBA + IA", "Resolução CNJ 332", "Resolução CNJ 615". Também usar quando o usuário pedir para escrever sobre IA generativa/agêntica no Judiciário, agentes autônomos em vara, automação de fluxos do PJe — mesmo sem dizer "dissertação". Saída padrão em .docx ABNT/ENFAM. NÃO usar para sentenças, despachos ou peças processuais — apenas para a dissertação.
---

# Dissertação ENFAM — Agentes de IA no Judiciário (PJe/TJBA)

Esta skill orienta a redação dos capítulos da dissertação do **Mestrado Profissional em Direito e Poder Judiciário da Escola Nacional de Formação e Aperfeiçoamento de Magistrados (ENFAM)** do usuário, cujo tema é **o uso de agentes de Inteligência Artificial nas secretarias das varas e comarcas, com foco no Processo Judicial Eletrônico (PJe) e no Tribunal de Justiça do Estado da Bahia (TJBA)**.

O trabalho culmina em um **produto final** — uma diretriz, minuta de resolução ou protocolo aplicável ao Poder Judiciário. Toda a escrita deve estar amarrada a esse desfecho desde o primeiro capítulo.

## 1. Quem é o autor e qual o tom da escrita

O autor é Juiz de Direito da 1ª Vara Criminal de Ubatã/BA e Juiz Eleitoral da 134ª ZE/BA, com especialização em Direito Digital e IA, mestrando ENFAM. Isso significa três coisas para a escrita:

1. **Autoridade epistêmica vivenciada.** Ele não está escrevendo *sobre* o judiciário; ele escreve *desde dentro dele*. A dissertação deve mobilizar a vivência judicial — fluxos reais de gabinete e secretaria, gargalos concretos, expedientes de cartório, audiências de custódia, protocolos do PJe — como **prova etnográfica argumentativa**, e não como anedota.

2. **Voz autoral em primeira pessoa moderada.** Em capítulos da ENFAM é aceitável (e valorizado) o uso de **"o pesquisador observou"**, **"na vivência deste magistrado"**, **"a prática forense da Vara X revela"**. Evite a primeira pessoa coloquial ("eu acho"). Prefira a primeira pessoa institucional ou a impessoal científica conforme a seção (ver §3).

3. **Humanização sem perda de rigor.** A dissertação ENFAM espera um pesquisador-juiz que dialoga com a doutrina **e** com o servidor da secretaria. Inclua, quando couber, vinhetas curtas (3–5 linhas) que situem o leitor no chão do fórum: a pilha de processos físicos remanescentes, o ritual da triagem matinal, o tempo médio que um analista leva para minutar um despacho de mero expediente. Esses pequenos quadros narrativos **não substituem** o argumento — eles o ancoram.

## 2. Estrutura canônica da dissertação ENFAM

A dissertação segue a estrutura de seis blocos, nesta ordem rigorosa. Cada capítulo a ser escrito deve ser identificado a qual bloco pertence:

| Bloco | Capítulo típico | Função argumentativa |
|---|---|---|
| **I. Introdução** | Cap. 1 | Apresentar problema, hipótese, justificativa, objetivos (geral/específicos), metodologia em síntese e estrutura da dissertação. |
| **II. Referencial Teórico** | Cap. 2 (e às vezes Cap. 3) | Construir o lastro doutrinário — IA, agentes autônomos, gestão judiciária, governança algorítmica, devido processo legal eletrônico. |
| **III. Metodologia** | Cap. 3 ou 4 | Explicitar o método (pesquisa aplicada, qualitativa, exploratória; estudo de caso PJe/TJBA; FIRAC ampliado; análise documental de normativos CNJ). |
| **IV. Análise / Resultados** | Cap. 4 ou 5 | Diagnóstico empírico: o que se faz hoje na secretaria, onde a IA agêntica já entra, onde poderia entrar, riscos observados. |
| **V. Produto** | Cap. 5 ou 6 | Apresentação fundamentada do produto: minuta de diretriz/resolução, manual operacional ou protocolo de implantação. |
| **VI. Conclusão** | Cap. final | Retomada dos achados, limites da pesquisa, agenda futura. |

Antes de escrever qualquer trecho, **identifique a qual bloco ele pertence** e adapte o registro: o Bloco II é doutrinário e pede densidade de citações; o Bloco IV é empírico e pede dados, fluxogramas verbais e vinhetas; o Bloco V é prescritivo e pede linguagem normativa.

## 3. Camadas obrigatórias da escrita

Toda seção substantiva da dissertação deve articular **quatro camadas** — não necessariamente em todos os parágrafos, mas equilibradamente ao longo do capítulo:

1. **Teórico-doutrinária** — autores, conceitos, debates. Ver `references/referencial-teorico.md`.
2. **Normativa** — Constituição, CPC, LGPD, Marco Civil, Resoluções CNJ (332/2020 e 615/2025 são centrais), Pacto Nacional do Judiciário pela IA, normativos TJBA. Ver `references/normativos.md`.
3. **Empírico-institucional** — PJe (arquitetura, módulos, APIs), fluxos das secretarias, dados do Justiça em Números, estrutura organizacional do TJBA. Ver `references/pje-tjba-contexto.md`.
4. **Vivencial-narrativa** — vinhetas, observações de campo, ilustrações concretas. Ver `references/tom-humanizado.md`.

**Regra prática para o equilíbrio**: em uma seção de ~3 páginas, espere abrir com camada teórica ou vivencial (gancho), desenvolver com normativa + empírica, e fechar amarrando ao produto final.

## 4. Eixo temático: agentes de IA, não apenas IA

Este é um ponto sensível. O trabalho **não é sobre IA generativa em geral** nem sobre **uso de chatbot por juiz**. É sobre **agentes** — sistemas que percebem o ambiente, decidem com base em objetivos e executam ações no mundo, com graus variáveis de autonomia (Russell & Norvig; Wooldridge). Aplicado à secretaria de vara, isso significa sistemas que:

- recebem o processo distribuído no PJe;
- classificam e triam (mero expediente, conclusão, decisão urgente);
- minutam atos ordinatórios e despachos de impulso;
- agendam audiências verificando pauta;
- expedem mandados, ofícios, intimações;
- monitoram prazos e fluxos críticos;
- operam sob supervisão humana (human-in-the-loop) ou em malha (human-on-the-loop).

Sempre que possível, distinga claramente: **IA preditiva** (analítica), **IA generativa** (geração de texto/imagem) e **IA agêntica** (orquestração de ações). A dissertação se concentra na terceira, mas dialoga com as duas primeiras. Ver `references/agentes-ia-judiciario.md`.

## 5. Fluxo de trabalho ao receber um pedido de capítulo

Quando o usuário solicitar a redação de um capítulo, seção ou trecho:

**Passo 1 — Diagnóstico.** Antes de escrever, identifique e (se necessário) confirme com o usuário:
- Qual bloco da estrutura? (I, II, III, IV, V ou VI)
- Qual é a tese/argumento central da seção?
- Qual extensão aproximada? (pp. ABNT, sabendo que 1 lauda ABNT ≈ 2.100 caracteres com espaços)
- Há material prévio do próprio usuário (notas, sumário, parágrafos já escritos) que deve ser incorporado?
- O capítulo dialoga com qual norma central? (ex: Cap. de governança → Res. CNJ 615/2025)

**Passo 2 — Estruturação prévia.** Antes de produzir prosa, devolva ao usuário um **esboço** em tópicos (3–8 subseções com 1 frase cada) para validação. Só avance para prosa após confirmação. Isso evita retrabalho em texto longo.

**Passo 3 — Redação.** Escreva em **prosa acadêmica corrida**, evitando bullets na dissertação propriamente dita. Bullets são aceitáveis apenas (i) no produto final, (ii) em quadros-síntese explicitamente formatados como tal. A regra ENFAM é prosa argumentativa.

**Passo 4 — Citações e referências.** Use o sistema **autor-data ABNT** (NBR 10520:2023) no corpo do texto: `(SUSSKIND, 2023, p. 47)`. Acumule as referências completas em uma lista que será exportada à parte (ver `scripts/gerar_capitulo.py`). Nunca invente citação ou página. Quando não tiver certeza da fonte, marque como `[FONTE A CONFIRMAR]` em vermelho conceitual e avise o usuário ao final.

**Passo 5 — Saída em .docx ABNT.** Por padrão, gere o capítulo como arquivo `.docx` formatado em ABNT/ENFAM (Times New Roman 12, espaçamento 1,5, recuo 1,25 cm, margens 3-2-3-2 cm). Use o gerador em `scripts/gerar_capitulo.py`. Sempre coloque o arquivo final em `/mnt/user-data/outputs/` e use `present_files` para entregá-lo.

**Passo 6 — Amarração ao produto final.** Toda seção substantiva deve, em algum ponto (geralmente no fechamento), antecipar como aquela discussão se reflete no produto final. Frases-bússola: *"Esta análise sustentará, no Capítulo X, o art. Y da minuta de resolução proposta"*; *"O achado empírico aqui descrito é o que justifica, no produto, a exigência de [tal salvaguarda]"*.

## 6. O produto final como horizonte permanente

O produto da dissertação ENFAM **não é um apêndice** — é a finalidade. Trate-o como o fim a que toda a argumentação se ordena. Possíveis formatos (a confirmar com o usuário):

- **Minuta de Resolução** do Conselho Nacional de Justiça ou do TJBA, com ementa, considerandos, articulado, anexos técnicos.
- **Diretriz operacional** para implantação de agentes de IA em secretarias, com fluxograma, matriz de responsabilidades (RACI) e indicadores.
- **Protocolo de governança algorítmica** com requisitos de auditabilidade, explicabilidade, supervisão humana e tratamento de dados pessoais.

Detalhes em `references/produto-final.md`.

Sempre que o usuário trouxer uma ideia ou achado, reflexione se ele se materializa em um artigo, parágrafo, considerando ou anexo do produto. Isso é o que distingue o Mestrado **Profissional** do Acadêmico.

## 7. Arquivos de referência (consultar conforme demanda)

Quando o pedido tocar diretamente um destes domínios, **leia o arquivo correspondente antes de redigir**:

- `references/estrutura-enfam.md` — formatação ABNT/ENFAM, ordem de elementos pré-textuais, padrões de citação.
- `references/referencial-teorico.md` — autores-chave, conceitos centrais, mapa de leituras.
- `references/normativos.md` — base normativa (CF, CPC, LGPD, Marco Civil, Resoluções CNJ, atos do TJBA).
- `references/pje-tjba-contexto.md` — arquitetura do PJe, fluxos de secretaria, organização do TJBA.
- `references/agentes-ia-judiciario.md` — taxonomia de agentes, casos de uso no judiciário, riscos típicos.
- `references/tom-humanizado.md` — técnicas narrativas, modelos de vinheta, registro autoral.
- `references/produto-final.md` — modelos de minuta de resolução, diretriz e protocolo.

## 8. O que NUNCA fazer

- Nunca produza texto com listas de bullets na dissertação propriamente dita (apenas em quadros explícitos ou no produto). A escrita ENFAM é prosa.
- Nunca invente citações, autores, números de processo, dados estatísticos do CNJ ou artigos de resolução. Se não souber, sinalize `[FONTE A CONFIRMAR]`.
- Nunca trate o tema como se fosse "IA no Direito em geral". É **agentes de IA em secretaria de vara**, com PJe e TJBA como recortes empíricos.
- Nunca use tom apologético ou tecno-otimista ingênuo. A dissertação ENFAM espera análise crítica: riscos de viés algorítmico, risco de delegação ilícita do ato judicial, opacidade, dependência de fornecedor, custos, infraestrutura.
- Nunca reduza o servidor da secretaria a peça substituível. O argumento é de **redesenho cooperativo** humano-IA, não de substituição.
- Nunca esqueça de amarrar a seção ao produto final.

## 9. Resumo operacional

> Quando o usuário pede um capítulo: **diagnóstico → esboço → confirmação → prosa em camadas → amarração ao produto → docx ABNT → entrega via `present_files`**.

A skill é, em essência, um copiloto de tese: você escreve **com** o pesquisador, mobilizando as quatro camadas e o horizonte do produto, em registro acadêmico aprofundado e humanizado.
