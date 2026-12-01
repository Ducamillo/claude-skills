# Pesquisa de precedentes: repetitivos do STJ, STF e TJBA

Objetivo: o ato só cita o que foi **encontrado e lido nesta sessão em fonte oficial**. Nada de ementa, relator, data ou número reconstruídos de memória. A lista de súmulas e temas em `~/.claude/skills/fazenda-publica-tjba/references/teses-e-fundamentos.md` é ponto de partida, mas os itens marcados `[verificar]` lá também passam por esta rotina antes de entrar no ato.

## Fontes oficiais (abrir no navegador; use abas novas)

| Tribunal | Onde | Para quê |
|---|---|---|
| STJ | https://processo.stj.jus.br/repetitivos/temas_repetitivos/ | Temas Repetitivos: questão submetida, tese firmada, situação (afetado, julgado, trânsito), **suspensão nacional**, acórdão paradigma |
| STJ | https://scon.stj.jus.br/SCON/ (Pesquisa de Jurisprudência) e Súmulas | acórdão, informativo, súmula |
| STF | https://jurisprudencia.stf.jus.br/ | acórdãos, súmulas e súmulas vinculantes, decisões |
| STF | https://portal.stf.jus.br/jurisprudenciaRepercussao/ | Temas de Repercussão Geral: tese, leading case, situação, suspensão nacional |
| TJBA | https://jurisprudencia.tjba.jus.br/ e https://www.tjba.jus.br/ (IRDR, IAC, súmulas, Núcleo de Gerenciamento de Precedentes) | IRDR, IAC, súmulas do TJBA, acórdãos das Seções/Câmaras Cíveis |
| Legislação | planalto.gov.br; legislabahia.ba.gov.br (lei estadual); sgt.cloud.cnj.jus.br (TPU) | texto vigente |

**Teste no Chrome em 01/12/2026:** STJ Temas Repetitivos, TJBA (jurisprudencia.tjba.jus.br) e SCON/STJ abriram (o SCON passa por uma verificação automática da Cloudflare de alguns segundos antes de liberar a pesquisa). O portal de **repercussão geral do STF** (portal.stf.jus.br/jurisprudenciaRepercussao/) respondeu **403 também no navegador**; jurisprudencia.stf.jus.br abriu, mas ficou em branco em 8 s (aplicação que carrega devagar). Para o STF, tente jurisprudencia.stf.jus.br com mais espera, ou a busca por "Tema NNN repercussão geral" no portal.stf.jus.br; se nada abrir, não cite o tema e use `[VERIFICAR PRECEDENTE]`.

Os endereços acima foram os informados em 01/12/2026; se algum não abrir ou mudou, procure o equivalente no portal oficial do tribunal e **diga ao juiz qual usou**. Alguns portais bloqueiam acesso automatizado fora do navegador (HTTP 403); no navegador funcionam.

## Rotina (por matéria do caso)

1. **Formule a questão jurídica em abstrato**, sem nome de parte, número de processo, CPF ou endereço (ex.: "juros de mora condenação Fazenda Pública servidor", "fornecimento de medicamento não incorporado SUS requisitos"). É a única coisa que sai para o navegador/buscadores.
2. **STJ — repetitivos.** Busque nos Temas Repetitivos por palavra-chave e, se houver, pela súmula ou pelo dispositivo. Para cada tema relevante registre: número do Tema, questão submetida, **tese firmada (texto literal)**, situação, paradigma (REsp/RMS, relator, órgão julgador, data do julgamento), se houve **modulação** ou **embargos pendentes**, e se há **determinação de suspensão** (art. 1.037, II, CPC) que alcance este processo.
3. **STF.** Busque Tema de Repercussão Geral, súmula vinculante, ADI/ADC/ADPF com eficácia erga omnes e acórdãos do Plenário/Turmas. Registre tema, tese literal, leading case, situação (mérito julgado, pendente), modulação e suspensão nacional (art. 1.035, § 5º, CPC).
4. **TJBA.** Busque IRDR e IAC em vigor, súmulas do TJBA e acórdãos recentes das Seções Cíveis/Câmaras da Fazenda sobre o ponto. Registre número do incidente ou do processo, tese, relator, data e se há suspensão dos processos na Bahia (art. 982, I, CPC).
5. **Hierarquia e atualidade.** Ordem: CF e leis > súmulas vinculantes e controle concentrado do STF > teses de repercussão geral > repetitivos do STJ > IRDR/IAC do TJBA > súmulas do STJ/TJBA > acórdãos isolados. Confirme que a tese **não foi superada** (overruling, distinção, alteração legislativa posterior, ex.: EC 113/2021; Lei 14.230/2021) e que o caso se enquadra na **ratio** (distinguishing, art. 489, § 1º, VI, CPC).
6. **Quadro de precedentes** (vai para o relatório ao juiz, não para o ato): tabela com Tribunal | Tema/número | tese (resumo fiel) | situação | data da consulta | como usado (aplicado, distinguido, afastado) | link da fonte.
7. **No ato**, cite assim, em uma linha, e só com o que consta do quadro:
   - Tema repetitivo: `(STJ, Tema Repetitivo n. [N], [REsp/RMS n.], Rel. [Min.], [órgão], j. [dd/mm/aaaa])`.
   - Repercussão geral: `(STF, Tema n. [N] da Repercussão Geral, [RE n.], Rel. [Min.], j. [dd/mm/aaaa])`.
   - TJBA: `(TJBA, [IRDR/IAC/Classe] n. [número], Rel. [Des.], [órgão], j. [dd/mm/aaaa])`.
   - Tese em bloco de **citação** (recuo de 3 cm), entre aspas, **literal** como na fonte; o resto do raciocínio em parágrafo comum.
8. **Se não achar**: não cite. Escreva `[VERIFICAR PRECEDENTE: tese pretendida]` e conte isso no relatório. Se a fonte estiver fora do ar, diga que não conseguiu conferir.

## Armadilhas que a pesquisa precisa cobrir

- **Tema afetado com suspensão nacional**: o caso pode exigir **sobrestamento** (despacho/decisão com movimento 25 → 11975 ou 25 → 265; ver `tpu-fazenda.md`) em vez de julgamento. Avise o juiz antes de minutar o mérito.
- **Tema julgado, mas com embargos ou modulação pendentes**: diga qual marco temporal vale (ex.: juros e correção contra a Fazenda: antes e depois de 09/12/2021).
- **Tese do STJ contrária à do STF** sobre o mesmo ponto: prevalece o STF; registre a divergência.
- **Súmula cancelada ou revisada**: confira a situação na fonte.
- **Precedente do TJBA contrário** à conclusão: enfrente (art. 489, § 1º, IV a VI, CPC) e explique a distinção; o juiz prefere admitir o obstáculo e superá-lo expressamente.
- **Informativo ou notícia de site** não é fonte: abra o acórdão ou a página do tema.

## Matérias de partida (confirmar tudo na rotina acima antes de citar)

MS contra ato de autoridade e liminar (Lei 12.016/2009; ADI 4.296); tutela contra a Fazenda (Lei 8.437/1992; Lei 9.494/1997; ADC 4); saúde (medicamentos e tratamentos; ver a seção 4 de `teses-e-fundamentos.md`); servidor (concurso, nomeação, remuneração, reajuste); cumprimento de sentença, precatório e RPV (art. 100 CF; EC 113/2021; art. 535 CPC); execução fiscal (Lei 6.830/1980; prescrição; redirecionamento; Súmulas do STJ); responsabilidade civil do Estado (art. 37, § 6º, CF; omissão); improbidade (Lei 14.230/2021); consectários e honorários (art. 85, § 3º, CPC); remessa necessária (art. 496 CPC).
