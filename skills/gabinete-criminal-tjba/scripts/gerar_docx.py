#!/usr/bin/env python3
"""Converte uma minuta em Markdown simples para .docx usando o textutil do macOS.

Uso: python3 -I gerar_docx.py minuta.md saida.docx

Suporta: títulos (#, ##, ###), negrito (**texto**), itálico (*texto*), listas (- item),
linhas em CAIXA ALTA isoladas (tratadas como títulos centralizados), parágrafos.
Formatação: Times New Roman 12, espaçamento 1,5, justificado, margens via CSS (textutil respeita parcialmente).
"""
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def inline(md: str) -> str:
    s = html.escape(md, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", s)
    return s


def convert(md_text: str) -> str:
    out = []
    in_list = False
    lines = md_text.splitlines()
    for raw in lines:
        line = raw.rstrip()
        stripped = line.strip()
        if not stripped:
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        if stripped.startswith("```"):
            continue
        is_bullet = bool(re.match(r"^[-*•]\s+", stripped)) or stripped.startswith("\t•")
        if not is_bullet and in_list:
            out.append("</ul>")
            in_list = False
        m = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if m:
            level = len(m.group(1))
            out.append(f'<h{level} class="h{level}">{inline(m.group(2))}</h{level}>')
            continue
        if is_bullet:
            if not in_list:
                out.append("<ul>")
                in_list = True
            item = re.sub(r"^[-*•]\s+", "", stripped).lstrip("\t• ")
            out.append(f"<li><p class=\"li\">{inline(item)}</p></li>")
            continue
        letters_only = re.sub(r"[^A-Za-zÀ-ÿ]", "", stripped)
        if letters_only and letters_only.isupper() and len(stripped) <= 90:
            out.append(f'<p class="caps">{inline(stripped)}</p>')
            continue
        out.append(f"<p>{inline(stripped)}</p>")
    if in_list:
        out.append("</ul>")
    body = "\n".join(out)
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<style>
  body {{ font-family: 'Times New Roman', Times, serif; font-size: 12pt; line-height: 1.5; }}
  p {{ text-align: justify; margin: 0 0 8pt 0; text-indent: 0; }}
  p.caps {{ text-align: center; font-weight: bold; margin: 10pt 0 10pt 0; }}
  p.li {{ margin: 0 0 4pt 0; }}
  h1.h1, h2.h2, h3.h3 {{ font-family: 'Times New Roman', Times, serif; font-weight: bold; margin: 12pt 0 6pt 0; }}
  h1.h1 {{ font-size: 12pt; text-align: center; text-transform: uppercase; }}
  h2.h2 {{ font-size: 12pt; }}
  h3.h3 {{ font-size: 12pt; font-style: italic; }}
  ul {{ margin: 0 0 8pt 0; }}
</style></head><body>
{body}
</body></html>"""


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2])
    if not src.is_file():
        print(f"arquivo não encontrado: {src}")
        return 1
    html_text = convert(src.read_text(encoding="utf-8"))
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html_text)
        tmp_path = tmp.name
    dst.parent.mkdir(parents=True, exist_ok=True)
    res = subprocess.run(
        ["/usr/bin/textutil", "-convert", "docx", "-output", str(dst), tmp_path],
        capture_output=True, text=True,
    )
    Path(tmp_path).unlink(missing_ok=True)
    if res.returncode != 0:
        print(res.stderr.strip() or "falha no textutil")
        return res.returncode
    print(f"gerado: {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
