#!/usr/bin/env python3
"""
analisar_parados.py — Analisa processos parados a partir de planilha Excel.

Uso:
    python3 analisar_parados.py \
        --input  /mnt/user-data/uploads/processos.xlsx \
        --output /mnt/user-data/outputs/processos_parados_YYYYMMDD.xlsx \
        --coluna-data "Data Última Movimentação" \
        --coluna-numero "Número do Processo" \
        --limiar 120

Se --coluna-data e --coluna-numero não forem fornecidos, o script tenta detectar
automaticamente pelas heurísticas de nome de coluna.
"""

import argparse
import sys
import re
from datetime import date, datetime
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ─── Heurísticas de detecção de colunas ─────────────────────────────────────

PADROES_DATA = re.compile(
    r'(data|dt|mov|andament|ult[ia]|last|modif|atuali)', re.IGNORECASE
)
PADROES_NUMERO = re.compile(
    r'(proc|num|nro|n[uú]mero|autos|cnj|id)', re.IGNORECASE
)
PADROES_FASE = re.compile(
    r'(fase|etapa|situac|status|estado|phase)', re.IGNORECASE
)
PADROES_CLASSE = re.compile(
    r'(class|assunt|tipo|naturez)', re.IGNORECASE
)
PADROES_RESP = re.compile(
    r'(respons|vara|juiz|serv|cartorio|unit)', re.IGNORECASE
)


def detectar_coluna(colunas, padrao):
    for c in colunas:
        if padrao.search(str(c)):
            return c
    return None


# ─── Classificação de urgência ───────────────────────────────────────────────

def classificar_urgencia(dias, limiar):
    """Retorna (label, cor_hex) com base nos dias parado."""
    if dias > 365:
        return 'CRÍTICO',  'FFCCCC'   # vermelho claro (fundo de linha)
    elif dias > limiar * 2:            # 2× o limiar = nível ALTO
        return 'ALTO',     'FFE4B2'   # laranja claro
    elif dias > limiar:                # acima do limiar = MÉDIO
        return 'MÉDIO',    'FFFFE0'   # amarelo claro
    elif dias >= 91:
        return 'ATENÇÃO',  'E8F5E9'   # verde muito claro
    else:
        return 'OK',       None


ORDEM_URGENCIA = {'CRÍTICO': 0, 'ALTO': 1, 'MÉDIO': 2, 'ATENÇÃO': 3, 'OK': 4}

COR_URGENCIA_FORTE = {
    'CRÍTICO': 'FF4444',
    'ALTO':    'FF8C00',
    'MÉDIO':   'DAA520',
    'ATENÇÃO': '228B22',
    'OK':      '333333',
}

# ─── Estilo helpers ──────────────────────────────────────────────────────────

HDR_FILL  = PatternFill('solid', start_color='003366')
HDR_FONT  = Font(bold=True, color='FFFFFF', name='Arial', size=10)
HDR_ALIGN = Alignment(horizontal='center', vertical='center', wrap_text=True)

THIN = Side(style='thin', color='AAAAAA')
THIN_BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def aplicar_cabecalho(sheet, colunas):
    sheet.append(colunas)
    for cell in sheet[1]:
        cell.fill  = HDR_FILL
        cell.font  = HDR_FONT
        cell.alignment = HDR_ALIGN
        cell.border = THIN_BORDER
    sheet.freeze_panes = 'A2'
    sheet.row_dimensions[1].height = 30


def ajustar_largura(sheet, max_width=50):
    for col in sheet.columns:
        max_len = max(
            (len(str(cell.value or '')) for cell in col),
            default=10
        )
        sheet.column_dimensions[get_column_letter(col[0].column)].width = min(max_len + 3, max_width)


def colorir_linha(sheet, row_idx, cor_hex):
    fill = PatternFill('solid', start_color=cor_hex)
    for cell in sheet[row_idx]:
        cell.fill = fill
        cell.border = THIN_BORDER
        cell.alignment = Alignment(vertical='center')


# ─── Processamento principal ─────────────────────────────────────────────────

def processar(input_path, output_path, col_data, col_numero, limiar):
    # Leitura
    try:
        df = pd.read_excel(input_path)
    except Exception as e:
        print(f"[ERRO] Não foi possível ler o arquivo: {e}", file=sys.stderr)
        sys.exit(1)

    colunas = df.columns.tolist()

    # Detecção automática de colunas
    if not col_data:
        col_data = detectar_coluna(colunas, PADROES_DATA)
        if not col_data:
            print("[ERRO] Não foi possível detectar a coluna de data. Use --coluna-data.", file=sys.stderr)
            sys.exit(1)
        print(f"[INFO] Coluna de data detectada: '{col_data}'")

    if not col_numero:
        col_numero = detectar_coluna(colunas, PADROES_NUMERO)
        if not col_numero:
            col_numero = colunas[0]
            print(f"[AVISO] Coluna de número não detectada. Usando '{col_numero}'.")
        else:
            print(f"[INFO] Coluna de número detectada: '{col_numero}'")

    col_fase  = detectar_coluna(colunas, PADROES_FASE)
    col_classe = detectar_coluna(colunas, PADROES_CLASSE)
    col_resp  = detectar_coluna(colunas, PADROES_RESP)

    # Converter data
    df[col_data] = pd.to_datetime(df[col_data], errors='coerce', dayfirst=True)

    hoje = pd.Timestamp.now().normalize()
    df['__dias_parado'] = (hoje - df[col_data]).dt.days.fillna(9999).astype(int)

    # Classificar
    df[['__urgencia', '__cor']] = df['__dias_parado'].apply(
        lambda d: pd.Series(classificar_urgencia(d, limiar))
    )

    parados = df[df['__urgencia'].isin(['CRÍTICO', 'ALTO', 'MÉDIO', 'ATENÇÃO'])].copy()
    parados = parados.sort_values(
        '__urgencia',
        key=lambda s: s.map(ORDEM_URGENCIA)
    )

    # ── Workbook ──────────────────────────────────────────────────────────────
    wb = Workbook()

    # ── ABA 1: PARADOS_PRIORIZADOS ────────────────────────────────────────────
    ws1 = wb.active
    ws1.title = 'PARADOS_PRIORIZADOS'

    cols_saida = [col_numero, 'Dias Parado', 'Urgência', col_data]
    if col_fase:   cols_saida.append(col_fase)
    if col_classe: cols_saida.append(col_classe)
    if col_resp:   cols_saida.append(col_resp)
    cols_label = [
        'Nº Processo', 'Dias Parado', 'Urgência', 'Última Movimentação'
    ]
    if col_fase:   cols_label.append('Fase')
    if col_classe: cols_label.append('Classe/Assunto')
    if col_resp:   cols_label.append('Responsável/Vara')

    aplicar_cabecalho(ws1, cols_label)

    for _, row in parados.iterrows():
        linha = [
            row[col_numero],
            row['__dias_parado'],
            row['__urgencia'],
            row[col_data].strftime('%d/%m/%Y') if pd.notna(row[col_data]) else 'S/D',
        ]
        if col_fase:   linha.append(row.get(col_fase, ''))
        if col_classe: linha.append(row.get(col_classe, ''))
        if col_resp:   linha.append(row.get(col_resp, ''))
        ws1.append(linha)
        ri = ws1.max_row
        if row['__cor']:
            colorir_linha(ws1, ri, row['__cor'])
        # Urgência em negrito colorido
        urg_cell = ws1.cell(row=ri, column=3)
        urg_cell.font = Font(bold=True, color=COR_URGENCIA_FORTE.get(row['__urgencia'], '000000'))

    # Linha de totais
    totais = {u: len(parados[parados['__urgencia'] == u]) for u in ['CRÍTICO','ALTO','MÉDIO','ATENÇÃO']}
    ws1.append([])
    ws1.append(['TOTAIS POR URGÊNCIA', '', '', ''] + [''] * (len(cols_label) - 4))
    for urg, qt in totais.items():
        ws1.append([urg, qt, '', ''])

    ajustar_largura(ws1)
    ws1.auto_filter.ref = f"A1:{get_column_letter(len(cols_label))}1"

    # ── ABA 2: RESUMO_EXECUTIVO ───────────────────────────────────────────────
    ws2 = wb.create_sheet('RESUMO_EXECUTIVO')

    ws2['A1'] = '📊 RESUMO EXECUTIVO — PROCESSOS PARADOS'
    ws2['A1'].font = Font(bold=True, size=14, color='003366')
    ws2.merge_cells('A1:D1')

    ws2['A3'] = 'ACERVO TOTAL ANALISADO'
    ws2['B3'] = len(df)
    ws2['A4'] = f'PROCESSOS PARADOS (> {limiar} dias)'
    ws2['B4'] = len(parados)
    ws2['A5'] = '% DO ACERVO PARADO'
    ws2['B5'] = f'{len(parados)/len(df)*100:.1f}%' if len(df) else '0%'

    ws2.append([])
    aplicar_cabecalho(ws2, ['Urgência', 'Quantidade', '% do Total Parado', 'Ação Recomendada'])
    acoes = {
        'CRÍTICO': 'Impulso imediato — risco de nulidade / prescrição',
        'ALTO':    'Providências urgentes na semana',
        'MÉDIO':   'Planejar andamento no mês',
        'ATENÇÃO': 'Monitorar e programar próximo ato',
    }
    for urg in ['CRÍTICO', 'ALTO', 'MÉDIO', 'ATENÇÃO']:
        qt = totais[urg]
        pct = f'{qt/len(parados)*100:.1f}%' if len(parados) else '0%'
        ws2.append([urg, qt, pct, acoes[urg]])
        ri = ws2.max_row
        fill_cor = {'CRÍTICO':'FFCCCC','ALTO':'FFE4B2','MÉDIO':'FFFFE0','ATENÇÃO':'E8F5E9'}.get(urg)
        if fill_cor:
            colorir_linha(ws2, ri, fill_cor)

    # Breakdown por fase (se disponível)
    if col_fase:
        ws2.append([])
        ws2.append(['--- DISTRIBUIÇÃO POR FASE ---'])
        ws2[ws2.max_row][0].font = Font(bold=True, color='003366')
        aplicar_cabecalho(ws2, ['Fase', 'Qtd Parados', 'Qtd Críticos', '% do Total'])
        fase_grp = parados.groupby(col_fase).agg(
            total=('__urgencia', 'count'),
            criticos=('__urgencia', lambda x: (x == 'CRÍTICO').sum())
        ).sort_values('total', ascending=False)
        for fase, row in fase_grp.iterrows():
            pct = f'{row["total"]/len(parados)*100:.1f}%'
            ws2.append([str(fase), row['total'], row['criticos'], pct])

    ajustar_largura(ws2)

    # ── ABA 3: AÇÃO_IMEDIATA ──────────────────────────────────────────────────
    ws3 = wb.create_sheet('AÇÃO_IMEDIATA')
    ws3['A1'] = '🚨 AÇÃO IMEDIATA — PROCESSOS CRÍTICOS (> 365 dias)'
    ws3['A1'].font = Font(bold=True, size=13, color='CC0000')
    ws3.merge_cells('A1:E1')

    criticos = parados[parados['__urgencia'] == 'CRÍTICO'].copy()

    cols_ai = ['Nº Processo', 'Dias Parado', 'Última Movimentação']
    if col_fase:   cols_ai.append('Fase')
    if col_resp:   cols_ai.append('Responsável/Vara')
    cols_ai.append('SUGESTÃO DE ATO')

    ws3.append([])
    aplicar_cabecalho(ws3, cols_ai)

    sugestao_generica = (
        "Verificar estado do processo; consultar andamentos no PJe; "
        "tomar providências cabíveis para dar impulso oficial ao feito (art. 2º, CPC)."
    )

    for _, row in criticos.iterrows():
        linha = [
            row[col_numero],
            row['__dias_parado'],
            row[col_data].strftime('%d/%m/%Y') if pd.notna(row[col_data]) else 'S/D',
        ]
        if col_fase:   linha.append(row.get(col_fase, ''))
        if col_resp:   linha.append(row.get(col_resp, ''))
        linha.append(sugestao_generica)
        ws3.append(linha)
        colorir_linha(ws3, ws3.max_row, 'FFCCCC')

    ajustar_largura(ws3)

    # ── Salvar ────────────────────────────────────────────────────────────────
    wb.save(output_path)
    print(f"[OK] Arquivo salvo em: {output_path}")

    # ── Sumário no terminal ───────────────────────────────────────────────────
    print("\n" + "═"*55)
    print(f"  📊 ANÁLISE DE PROCESSOS PARADOS — {date.today().strftime('%d/%m/%Y')}")
    print("═"*55)
    print(f"  Total do acervo analisado : {len(df):>6} processos")
    print(f"  Processos parados (>{limiar}d): {len(parados):>6} ({len(parados)/len(df)*100:.1f}%)")
    print()
    for urg in ['CRÍTICO', 'ALTO', 'MÉDIO', 'ATENÇÃO']:
        emoji = {'CRÍTICO':'🔴','ALTO':'🟠','MÉDIO':'🟡','ATENÇÃO':'🟢'}[urg]
        print(f"  {emoji} {urg:<8}: {totais[urg]:>5} processos")
    print("═"*55)

    if len(criticos):
        print(f"\n  ⚡ Top processos mais antigos:")
        for i, (_, r) in enumerate(criticos.head(5).iterrows(), 1):
            fase_txt = f" [{r[col_fase]}]" if col_fase else ""
            print(f"    {i}. {r[col_numero]} — {r['__dias_parado']} dias{fase_txt}")


# ─── CLI ─────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Analisar processos parados')
    parser.add_argument('--input',  required=True, help='Planilha de entrada (.xlsx/.csv)')
    parser.add_argument('--output', required=True, help='Relatório de saída (.xlsx)')
    parser.add_argument('--coluna-data',   default=None, help='Nome da coluna de data')
    parser.add_argument('--coluna-numero', default=None, help='Nome da coluna de número')
    parser.add_argument('--limiar', type=int, default=120, help='Dias de inatividade (padrão: 120)')
    args = parser.parse_args()

    processar(
        input_path=args.input,
        output_path=args.output,
        col_data=args.coluna_data,
        col_numero=args.coluna_numero,
        limiar=args.limiar,
    )
