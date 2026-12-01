---
name: fazenda-publica-tjba
description: "Minutar despacho, decisão, liminar ou sentença de Fazenda Pública no TJBA (Estado da Bahia, Município, autarquia): mandado de segurança, tutela contra a Fazenda, saúde, servidor civil/militar, concurso, cumprimento de sentença contra a Fazenda, precatório, RPV, honorários dativos, execução fiscal, desapropriação, responsabilidade do Estado, improbidade. Dispara em \"minutar decisão de fazenda\", \"liminar no MS\", \"decidir a impugnação do Estado\", \"expedir RPV/precatório\", \"exceção de pré-executividade\", \"execução fiscal\", \"medicamento\", \"servidor\", \"PM\", \"concurso\", ou quando o usuário anexar autos em que um ente público é parte e pedir o ato. Delega ao agente fazenda-publica-tjba."
---

# Minutar ato de Fazenda Pública (TJBA)

Esta skill é o atalho `/fazenda-publica-tjba`. O trabalho é feito pelo agente **fazenda-publica-tjba** (`~/.claude/agents/fazenda-publica-tjba.md`), que carrega as referências desta pasta.

## Como proceder

1. Reúna o material do usuário: caminho do PDF dos autos, texto colado, ou resumo oral; o ato pedido; o juízo (Salvador ou Ubatã), se informado; a direção já decidida pelo juiz, se houver.
2. Lance o agente com a ferramenta Agent, `subagent_type: "fazenda-publica-tjba"`, repassando integralmente esse material e os caminhos dos arquivos. Se o agente não estiver disponível na sessão (tipo desconhecido), execute você mesmo as instruções de `~/.claude/agents/fazenda-publica-tjba.md`, lendo os arquivos de `references/`.
3. Entregue ao usuário o relatório final do agente: tipo de ato e juízo, resumo do decidido, caminho do arquivo `.md`/`.docx`, lista de marcadores `[CONFERIR]`/`[VERIFICAR]` e pontos de atenção.

Para o fluxo completo (ler no PJe, pesquisar repetitivos STJ/STF/TJBA, minutar, formatar Arial 14, salvar, TPU e encaminhar à assinatura), use a skill `/fazenda-publica-pje`.

## Arquivos

- `references/estilo-e-estrutura.md` — cabeçalho, estrutura por ato, fecho, estilo do juiz.
- `references/teses-e-fundamentos.md` — base legal e precedentes por matéria.
- `references/modelos.md` — esqueletos de despacho, liminar (deferida/indeferida), tutela de saúde, impugnação ao cumprimento, execução fiscal, sentença de MS.
- `references/exemplos-do-juiz.md` — decisões reais do juiz para calibrar o tom.
- `scripts/pdftext` — extrai texto de PDF (PDFKit). `scripts/gerar_docx.py` — gera .docx com textutil.
