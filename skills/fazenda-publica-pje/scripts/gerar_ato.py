#!/usr/bin/env python3
"""Converte a minuta (Markdown simples) em .docx e/ou HTML no padrao do gabinete.

Padrao fixo (pedido do juiz): Arial 14 no .docx (no editor do PJe o mesmo corpo é tamanho 5 = 18pt: o HTML sai em 18pt), texto justificado, espacamento 1,5,
citacoes de jurisprudencia com recuo esquerdo de 3 cm, data e nome do juiz centralizados.

Uso:
  python3 -I gerar_ato.py minuta.md --docx saida.docx [--html saida.html]

Convencoes da minuta (.md):
  # Titulo             negrito, centralizado (ex.: DECISAO)
  ## Titulo            negrito, alinhado a esquerda (ex.: I. RELATORIO)
  ### Titulo           negrito e italico, a esquerda
  > texto              CITACAO de jurisprudencia/lei: recuo de 3 cm, justificado
  :: texto             paragrafo CENTRALIZADO (data e nome do juiz, no fecho)
  - item               item de lista (recuo 1,25 cm, marcador)
  **negrito**  *italico*
  paragrafo comum      justificado, sem recuo
Ignorados: cabecalho YAML inicial (--- ... ---), comentarios <!-- ... --> e tudo
depois de <!-- FIM DO ATO -->. Marcadores [CONFERIR ...], [VERIFICAR ...] e
[DECISAO DO JUIZ ...] sao listados no terminal (e mantidos no texto).
So biblioteca padrao; nada a instalar.
"""
import argparse
import html
import re
import sys
import zipfile
from pathlib import Path

FONT = "Arial"
SIZE_HALF_PT = 28          # 14 pt
LINE = 360                 # 1,5 (240 = simples)
AFTER = 120                # 6 pt depois do paragrafo
CITE_LEFT_TW = 1701        # 3 cm em twips (1 cm = 566,93)
LIST_LEFT_TW = 709         # 1,25 cm
CITE_LEFT_CM = 3
MARKER_RE = re.compile(r"\[(?:CONFERIR|VERIFICAR|DECIS[ÃA]O DO JUIZ|JUIZ DECIDE)[^\]]*\]", re.I)


# ---------------------------------------------------------------- leitura
def parse(md: str):
    """Devolve lista de (kind, text). kind: h1,h2,h3,cite,center,li,p."""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    md = md.split("<!-- FIM DO ATO -->")[0]
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    out = []
    for raw in md.splitlines():
        s = raw.strip()
        if not s or s.startswith("```"):
            continue
        if s.startswith("### "):
            out.append(("h3", s[4:]))
        elif s.startswith("## "):
            out.append(("h2", s[3:]))
        elif s.startswith("# "):
            out.append(("h1", s[2:]))
        elif s.startswith(">"):
            out.append(("cite", s.lstrip(">").strip()))
        elif s.startswith("::"):
            out.append(("center", s[2:].strip()))
        elif re.match(r"^[-•]\s+", s):
            out.append(("li", re.sub(r"^[-•]\s+", "", s)))
        else:
            out.append(("p", s))
    return out


def runs(text: str):
    """Quebra **negrito** e *italico* em [(texto, bold, italic)]."""
    tokens = re.split(r"(\*\*.+?\*\*|(?<!\*)\*(?!\*).+?(?<!\*)\*(?!\*))", text)
    res = []
    for t in tokens:
        if not t:
            continue
        if t.startswith("**") and t.endswith("**") and len(t) > 4:
            res.append((t[2:-2], True, False))
        elif t.startswith("*") and t.endswith("*") and len(t) > 2:
            res.append((t[1:-1], False, True))
        else:
            res.append((t, False, False))
    return res


# ---------------------------------------------------------------- DOCX
def xml_esc(t: str) -> str:
    return html.escape(t, quote=False)


def w_run(text, bold=False, italic=False):
    props = f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}" w:eastAsia="{FONT}"/>'
    if bold:
        props += "<w:b/><w:bCs/>"
    if italic:
        props += "<w:i/><w:iCs/>"
    props += f'<w:sz w:val="{SIZE_HALF_PT}"/><w:szCs w:val="{SIZE_HALF_PT}"/>'
    return f'<w:r><w:rPr>{props}</w:rPr><w:t xml:space="preserve">{xml_esc(text)}</w:t></w:r>'


def w_par(kind, text):
    jc, ind, force_b, force_i, keep = "both", "", False, False, False
    if kind == "h1":
        jc, force_b, keep = "center", True, True
    elif kind == "h2":
        jc, force_b, keep = "left", True, True
    elif kind == "h3":
        jc, force_b, force_i, keep = "left", True, True, True
    elif kind == "center":
        jc = "center"
    elif kind == "cite":
        ind = f'<w:ind w:left="{CITE_LEFT_TW}"/>'
    elif kind == "li":
        jc = "both"
        ind = f'<w:ind w:left="{LIST_LEFT_TW}" w:hanging="283"/>'
        text = "•\t" + text
    ppr = ("<w:pPr>" + ("<w:keepNext/>" if keep else "") +
           f'<w:spacing w:after="{AFTER}" w:line="{LINE}" w:lineRule="auto"/>' + ind +
           f'<w:jc w:val="{jc}"/></w:pPr>')
    body = ""
    for t, b, i in runs(text):
        body += w_run(t, b or force_b, i or force_i)
    return f"<w:p>{ppr}{body}</w:p>"


def build_docx(blocks, path: Path):
    body = "".join(w_par(k, t) for k, t in blocks)
    sect = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1701" w:right="1134" w:bottom="1134" w:left="1701" '
            'w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>')
    ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    document = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {ns}><w:body>{body}{sect}</w:body></w:document>'
    styles = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {ns}><w:docDefaults>'
              f'<w:rPrDefault><w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}" w:eastAsia="{FONT}"/>'
              f'<w:sz w:val="{SIZE_HALF_PT}"/><w:szCs w:val="{SIZE_HALF_PT}"/><w:lang w:val="pt-BR"/></w:rPr></w:rPrDefault>'
              f'<w:pPrDefault><w:pPr><w:spacing w:after="{AFTER}" w:line="{LINE}" w:lineRule="auto"/><w:jc w:val="both"/></w:pPr></w:pPrDefault>'
              '</w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style></w:styles>')
    content_types = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                     '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                     '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                     '<Default Extension="xml" ContentType="application/xml"/>'
                     '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                     '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
                     '</Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
            '</Relationships>')
    doc_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
                '</Relationships>')
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", document)
        z.writestr("word/styles.xml", styles)
        z.writestr("word/_rels/document.xml.rels", doc_rels)


# ---------------------------------------------------------------- HTML (colar no editor do PJe)
PJE_SIZE = "18pt"   # no editor do PJe, "Arial 14" do juiz = tamanho 5 da lista (18pt)
BASE = f"font-family:{FONT},Helvetica,sans-serif;font-size:{PJE_SIZE};line-height:1.5;margin:0 0 6pt 0;"


def h_inline(text, force_b=False, force_i=False):
    out = ""
    for t, b, i in runs(text):
        s = html.escape(t, quote=False)
        if b or force_b:
            s = f"<strong>{s}</strong>"
        if i or force_i:
            s = f"<em>{s}</em>"
        out += s
    return out


def build_html(blocks, path: Path):
    parts = []
    for kind, text in blocks:
        if kind == "h1":
            parts.append(f'<p style="{BASE}text-align:center;">{h_inline(text, True)}</p>')
        elif kind == "h2":
            parts.append(f'<p style="{BASE}text-align:left;">{h_inline(text, True)}</p>')
        elif kind == "h3":
            parts.append(f'<p style="{BASE}text-align:left;">{h_inline(text, True, True)}</p>')
        elif kind == "center":
            parts.append(f'<p style="{BASE}text-align:center;">{h_inline(text)}</p>')
        elif kind == "cite":
            parts.append(f'<p style="{BASE}text-align:justify;margin-left:{CITE_LEFT_CM}cm;">{h_inline(text)}</p>')
        elif kind == "li":
            parts.append(f'<p style="{BASE}text-align:justify;margin-left:1.25cm;text-indent:-0.5cm;">&bull;&nbsp;{h_inline(text)}</p>')
        else:
            parts.append(f'<p style="{BASE}text-align:justify;">{h_inline(text)}</p>')
    doc = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Ato</title></head><body>\n'
           + "\n".join(parts) + "\n</body></html>")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(doc, encoding="utf-8")


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("minuta")
    ap.add_argument("--docx")
    ap.add_argument("--html")
    a = ap.parse_args()
    src = Path(a.minuta)
    if not src.is_file():
        print(f"arquivo nao encontrado: {src}")
        return 1
    if not (a.docx or a.html):
        print("informe --docx e/ou --html")
        return 2
    md = src.read_text(encoding="utf-8")
    blocks = parse(md)
    if a.docx:
        build_docx(blocks, Path(a.docx))
        print(f"gerado: {a.docx}")
    if a.html:
        build_html(blocks, Path(a.html))
        print(f"gerado: {a.html}")
    marks = MARKER_RE.findall("\n".join(t for _, t in blocks))
    if marks:
        print(f"ATENCAO: {len(marks)} marcador(es) pendente(s) no texto:")
        for m in marks:
            print("  ", m)
    return 0


if __name__ == "__main__":
    sys.exit(main())
