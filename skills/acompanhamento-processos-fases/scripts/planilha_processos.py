#!/usr/bin/env python3
"""Planilha de acompanhamento de processos de adesão/contratação por fase.

Uso:
  python3 planilha_processos.py gerar  saida.xlsx [--exemplos]
  python3 planilha_processos.py parados planilha.xlsx [--dias 30]
  python3 planilha_processos.py resumo  planilha.xlsx

Requer: pip3 install openpyxl
"""
import argparse
import datetime as dt
import sys

try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.formatting.rule import CellIsRule, FormulaRule
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.datavalidation import DataValidation
except ImportError:
    sys.exit("Falta a biblioteca openpyxl. Instale com:  pip3 install openpyxl")

FASES = [
    "01 Manifestação de interesse",
    "02 Recebimento e triagem de documentos",
    "03 Análise documental e elegibilidade",
    "04 Análise técnica",
    "05 Análise jurídica",
    "06 Ajustes e negociação da minuta",
    "07 Aprovação da autoridade",
    "08 Assinatura",
    "09 Publicação do extrato",
    "10 Implementação / integração técnica",
    "11 Monitoramento e renovação",
]
SITUACOES = [
    "Em andamento",
    "Aguardando parceiro",
    "Aguardando área técnica",
    "Aguardando jurídico",
    "Aguardando autoridade",
    "Suspenso",
    "Concluído",
    "Arquivado",
]
INSTRUMENTOS = [
    "ACT (adesão)", "ACT (novo)", "Termo de adesão", "Contrato", "Dispensa",
    "Inexigibilidade", "Adesão a ata", "Aditivo / prorrogação", "Outro",
]
SETORES = ["Telecomunicações", "Bancos / financeiro", "Aplicativos / plataformas",
           "Varejo / outros", "Órgão público", "Outro"]
RISCOS = ["Baixo", "Médio", "Alto"]

COLUNAS = [  # (título, largura)
    ("ID", 7), ("Nº do processo (SEI)", 22), ("Parceiro / fornecedor", 30),
    ("CNPJ", 20), ("Setor", 22), ("Instrumento", 22), ("Fase", 36),
    ("Situação", 24), ("Data de entrada", 14), ("Última movimentação", 16),
    ("Dias sem movimentação", 14), ("Alerta", 12), ("Prazo da próxima ação", 16),
    ("Responsável", 22), ("Pendência / gargalo", 40), ("Próximo passo", 40),
    ("Risco", 10), ("Observações", 40),
]
NLINHAS = 300  # linhas pré-formatadas

AZUL = PatternFill("solid", fgColor="1F3864")
CINZA = PatternFill("solid", fgColor="F2F2F2")
BORDA = Border(*(Side(style="thin", color="BFBFBF"),) * 4)
BRANCO_B = Font(bold=True, color="FFFFFF")


def gerar(caminho, exemplos):
    wb = Workbook()

    # --- Parâmetros e listas
    pr = wb.active
    pr.title = "Parametros"
    pr["A1"], pr["B1"] = "Dias para ATENÇÃO", 15
    pr["A2"], pr["B2"] = "Dias para PARADO", 30
    pr["A4"] = "Edite apenas as células B1 e B2. As listas abaixo alimentam os menus da aba Processos."
    for col, (nome, lista) in enumerate(
        [("Fases", FASES), ("Situações", SITUACOES), ("Instrumentos", INSTRUMENTOS),
         ("Setores", SETORES), ("Riscos", RISCOS)], start=1):
        pr.cell(row=6, column=col, value=nome).font = Font(bold=True)
        for i, v in enumerate(lista, start=7):
            pr.cell(row=i, column=col, value=v)
        pr.column_dimensions[get_column_letter(col)].width = 38
    pr["A1"].font = pr["A2"].font = Font(bold=True)

    # --- Processos
    ws = wb.create_sheet("Processos", 0)
    for c, (titulo, larg) in enumerate(COLUNAS, start=1):
        cel = ws.cell(row=1, column=c, value=titulo)
        cel.fill, cel.font, cel.border = AZUL, BRANCO_B, BORDA
        cel.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        ws.column_dimensions[get_column_letter(c)].width = larg
    ws.row_dimensions[1].height = 34
    ws.freeze_panes = "D2"

    fim = NLINHAS + 1
    for r in range(2, fim + 1):
        ws.cell(row=r, column=11, value=f'=IF(J{r}="","",TODAY()-J{r})')
        ws.cell(row=r, column=12, value=(
            f'=IF(OR(H{r}="Concluído",H{r}="Arquivado",J{r}=""),"",'
            f'IF(K{r}>=Parametros!$B$2,"PARADO",IF(K{r}>=Parametros!$B$1,"ATENÇÃO","OK")))'))
        for c in range(1, len(COLUNAS) + 1):
            cel = ws.cell(row=r, column=c)
            cel.border = BORDA
            cel.alignment = Alignment(wrap_text=True, vertical="top")
        for c in (9, 10, 13):
            ws.cell(row=r, column=c).number_format = "dd/mm/yyyy"
        ws.cell(row=r, column=1, value=r - 1)

    def lista(col_letra, n, ref_col):
        rng = f"=Parametros!${ref_col}$7:${ref_col}${6 + n}"
        dv = DataValidation(type="list", formula1=rng, allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"{col_letra}2:{col_letra}{fim}")

    lista("E", len(SETORES), "D")
    lista("F", len(INSTRUMENTOS), "C")
    lista("G", len(FASES), "A")
    lista("H", len(SITUACOES), "B")
    lista("Q", len(RISCOS), "E")
    dv_data = DataValidation(type="date", operator="greaterThan", formula1="36526",
                             allow_blank=True, showErrorMessage=True,
                             errorTitle="Data inválida", error="Digite uma data (dd/mm/aaaa).")
    ws.add_data_validation(dv_data)
    for col in ("I", "J", "M"):
        dv_data.add(f"{col}2:{col}{fim}")

    ws.conditional_formatting.add(f"L2:L{fim}", CellIsRule(
        operator="equal", formula=['"PARADO"'],
        fill=PatternFill("solid", bgColor="F8CBAD"), font=Font(bold=True, color="9C0006")))
    ws.conditional_formatting.add(f"L2:L{fim}", CellIsRule(
        operator="equal", formula=['"ATENÇÃO"'],
        fill=PatternFill("solid", bgColor="FFE699"), font=Font(bold=True, color="7F6000")))
    ws.conditional_formatting.add(f"L2:L{fim}", CellIsRule(
        operator="equal", formula=['"OK"'],
        fill=PatternFill("solid", bgColor="C6E0B4"), font=Font(color="375623")))
    ws.conditional_formatting.add(f"M2:M{fim}", FormulaRule(
        formula=['AND($M2<>"",$M2<TODAY(),$H2<>"Concluído",$H2<>"Arquivado")'],
        fill=PatternFill("solid", bgColor="F8CBAD")))
    ws.conditional_formatting.add(f"Q2:Q{fim}", CellIsRule(
        operator="equal", formula=['"Alto"'], font=Font(bold=True, color="9C0006")))
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUNAS))}{fim}"

    if exemplos:
        hoje = dt.date.today()
        dados = [
            ("EXEMPLO 0001/2026", "Operadora Exemplo S.A. (FICTÍCIA)", "Telecomunicações",
             "ACT (adesão)", FASES[4], "Aguardando jurídico", 60, 3, "Revisar cláusula de dados",
             "Emitir manifestação jurídica", "Alto"),
            ("EXEMPLO 0002/2026", "Banco Exemplo (FICTÍCIO)", "Bancos / financeiro",
             "Termo de adesão", FASES[1], "Aguardando parceiro", 45, 40,
             "Falta procuração do signatário", "Cobrar documento por e-mail", "Médio"),
            ("EXEMPLO 0003/2026", "App Exemplo Ltda. (FICTÍCIA)", "Aplicativos / plataformas",
             "Termo de adesão", FASES[0], "Em andamento", 10, 8,
             "Manifestação só por e-mail", "Juntar e-mail ao processo e pedir termo", "Baixo"),
        ]
        for i, d in enumerate(dados, start=2):
            (proc, parc, setor, inst, fase, sit, entrada, ult, pend, prox, risco) = d
            vals = {2: proc, 3: parc, 5: setor, 6: inst, 7: fase, 8: sit,
                    9: hoje - dt.timedelta(days=entrada), 10: hoje - dt.timedelta(days=ult),
                    15: pend, 16: prox, 17: risco}
            for c, v in vals.items():
                ws.cell(row=i, column=c, value=v)

    # --- Painel
    pn = wb.create_sheet("Painel", 1)
    pn["A1"] = "Painel de acompanhamento"
    pn["A1"].font = Font(bold=True, size=14)
    pn["A2"] = '="Atualizado em "&TEXT(TODAY(),"dd/mm/yyyy")'
    pn["A4"], pn["B4"] = "Processos ativos", f'=COUNTA(Processos!B2:B{fim})-COUNTIF(Processos!H2:H{fim},"Concluído")-COUNTIF(Processos!H2:H{fim},"Arquivado")'
    pn["A5"], pn["B5"] = "PARADOS", f'=COUNTIF(Processos!L2:L{fim},"PARADO")'
    pn["A6"], pn["B6"] = "ATENÇÃO", f'=COUNTIF(Processos!L2:L{fim},"ATENÇÃO")'
    pn["A7"], pn["B7"] = "Risco ALTO (ativos)", f'=COUNTIFS(Processos!Q2:Q{fim},"Alto",Processos!H2:H{fim},"<>Concluído",Processos!H2:H{fim},"<>Arquivado")'
    pn["A8"], pn["B8"] = "Prazos vencidos", f'=SUMPRODUCT((Processos!M2:M{fim}<>"")*(Processos!M2:M{fim}<TODAY())*(Processos!H2:H{fim}<>"Concluído")*(Processos!H2:H{fim}<>"Arquivado"))'
    for r in range(4, 9):
        pn.cell(row=r, column=1).font = Font(bold=True)
    pn["A10"], pn["B10"] = "Por fase", "Qtde"
    pn["A10"].font = pn["B10"].font = BRANCO_B
    pn["A10"].fill = pn["B10"].fill = AZUL
    for i, f in enumerate(FASES, start=11):
        pn.cell(row=i, column=1, value=f)
        pn.cell(row=i, column=2, value=f'=COUNTIF(Processos!G2:G{fim},A{i})')
    r0 = 11 + len(FASES) + 1
    pn.cell(row=r0, column=1, value="Por situação").font = BRANCO_B
    pn.cell(row=r0, column=2, value="Qtde").font = BRANCO_B
    pn.cell(row=r0, column=1).fill = pn.cell(row=r0, column=2).fill = AZUL
    for i, s in enumerate(SITUACOES, start=r0 + 1):
        pn.cell(row=i, column=1, value=s)
        pn.cell(row=i, column=2, value=f'=COUNTIF(Processos!H2:H{fim},A{i})')
    pn.column_dimensions["A"].width = 42
    pn.column_dimensions["B"].width = 12

    wb.save(caminho)
    print(f"Planilha criada: {caminho}")


def _ler(caminho):
    wb = load_workbook(caminho, data_only=False)
    ws = wb["Processos"]
    cab = [c.value for c in ws[1]]
    idx = {nome: i for i, nome in enumerate(cab)}
    linhas = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if not row[idx["Nº do processo (SEI)"]] and not row[idx["Parceiro / fornecedor"]]:
            continue
        linhas.append({k: row[i] for k, i in idx.items()})
    return linhas


def _data(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    return None


def parados(caminho, dias):
    hoje = dt.date.today()
    saida = []
    for l in _ler(caminho):
        if l["Situação"] in ("Concluído", "Arquivado"):
            continue
        ult = _data(l["Última movimentação"]) or _data(l["Data de entrada"])
        if ult is None:
            saida.append((9999, l))
            continue
        d = (hoje - ult).days
        if d >= dias:
            saida.append((d, l))
    saida.sort(key=lambda x: -x[0])
    if not saida:
        print(f"Nenhum processo ativo parado há {dias} dias ou mais.")
        return
    print(f"Processos ativos sem movimentação há {dias}+ dias ({len(saida)}):\n")
    for d, l in saida:
        dd = "sem data" if d == 9999 else f"{d} dias"
        print(f"- {l['Nº do processo (SEI)']} | {l['Parceiro / fornecedor']} | {l['Fase']} | "
              f"{l['Situação']} | {dd}\n    pendência: {l['Pendência / gargalo'] or '-'}"
              f"\n    próximo passo: {l['Próximo passo'] or '-'} | resp.: {l['Responsável'] or '-'}")


def resumo(caminho):
    ls = _ler(caminho)
    ativos = [l for l in ls if l["Situação"] not in ("Concluído", "Arquivado")]
    print(f"Total cadastrados: {len(ls)} | ativos: {len(ativos)}\n")
    print("Por fase (ativos):")
    for f in FASES:
        n = sum(1 for l in ativos if l["Fase"] == f)
        if n:
            print(f"  {f}: {n}")
    print("\nPor situação (ativos):")
    for s in SITUACOES:
        n = sum(1 for l in ativos if l["Situação"] == s)
        if n:
            print(f"  {s}: {n}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gerar")
    g.add_argument("saida")
    g.add_argument("--exemplos", action="store_true", help="inclui 3 linhas FICTÍCIAS de exemplo")
    p = sub.add_parser("parados")
    p.add_argument("planilha")
    p.add_argument("--dias", type=int, default=30)
    r = sub.add_parser("resumo")
    r.add_argument("planilha")
    a = ap.parse_args()
    if a.cmd == "gerar":
        gerar(a.saida, a.exemplos)
    elif a.cmd == "parados":
        parados(a.planilha, a.dias)
    else:
        resumo(a.planilha)


if __name__ == "__main__":
    main()
