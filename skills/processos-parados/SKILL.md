---
name: processos-parados
description: >
  Use SEMPRE que o usuário precisar identificar, analisar ou reportar processos parados há
  mais de 120 dias a partir de planilha Excel (.xlsx, .xls, .csv). Dispara em: "processos
  parados", "processos sem movimentação", "processos inativos", "acervo parado", "sem
  andamento há X dias", "processos esquecidos", "análise de inatividade processual",
  "relatório de processos parados", "filtrar processos sem movimentação", "quais processos
  estão parados", "parado há mais de X dias", "backlog parado", "processos estagnados".
  Também usar quando o usuário subir planilha de processos e pedir análise de tempo de
  inatividade. Gera: (1) relatório .xlsx colorido com classificação de risco por tempo
  de parada, (2) resumo executivo por fase/classe, (3) lista de ação imediata priorizada.
  Use mesmo sem arquivo — oriente o usuário e aguarde o upload.
---

# Skill: Análise de Processos Parados

## Objetivo

Identificar processos sem movimentação há mais de **120 dias** (limiar padrão, ajustável),
classificar por gravidade e gerar relatório Excel priorizado para tomada de decisão imediata.

---

## Passo 0 — Verificar se o arquivo foi subido

Se o usuário ainda **não subiu** o arquivo:

> "Para analisar os processos parados, preciso da sua planilha. Pode ser .xlsx, .xls ou .csv.
> O ideal é que contenha ao menos estas colunas:
> - **Número do processo** (CNJ ou interno)
> - **Data do último andamento / última movimentação**
> - **Fase processual** (opcional, mas recomendado)
> - **Classe / Assunto** (opcional)
> - **Parte / Réu / Autor** (opcional)
> - **Responsável / Vara** (opcional)
>
> Se a sua planilha tiver nomes de coluna diferentes, sem problema — me diga quais são e eu me adapto."

Aguarde o upload antes de prosseguir.

---

## Passo 1 — Ler e inspecionar a planilha

```bash
# Inspecionar estrutura sem carregar tudo
python3 - << 'EOF'
import pandas as pd, sys
df = pd.read_excel('/mnt/user-data/uploads/<arquivo>', nrows=5)
print(df.columns.tolist())
print(df.dtypes)
print(df.head(3).to_string())
EOF
```

- Identificar automaticamente qual coluna contém a **data da última movimentação**
  (procurar por: "data", "último andamento", "última movimentação", "dt_", "data_ult", "mov")
- Identificar coluna de número do processo
- Se houver ambiguidade, perguntar ao usuário antes de prosseguir

---

## Passo 2 — Calcular inatividade e classificar

Limiar padrão: **120 dias**. Se o usuário especificou outro valor, use-o.

### Faixas de classificação (ajustáveis):

| Faixa         | Dias parado     | Cor (openpyxl)     | Urgência     |
|---------------|-----------------|--------------------|--------------|
| 🔴 CRÍTICO    | > 365 dias      | Vermelho `FF0000`  | Máxima       |
| 🟠 ALTO       | 241 – 365 dias  | Laranja `FF8C00`   | Alta         |
| 🟡 MÉDIO      | 121 – 240 dias  | Amarelo `FFD700`   | Moderada     |
| 🟢 ATENÇÃO    | 91 – 120 dias   | Verde claro `90EE90`| Preventiva  |
| ⚪ OK         | < 91 dias       | Sem cor            | (não incluso)|

> **Nota**: processos com ≤ 90 dias são apenas registrados no total geral, não entram
> na lista de parados.

```python
import pandas as pd
from datetime import date

df['dias_parado'] = (pd.Timestamp.now() - pd.to_datetime(df['<coluna_data>'])).dt.days

def classificar(dias):
    if dias > 365:   return 'CRÍTICO', 'FF0000'
    if dias > 240:   return 'ALTO',    'FF8C00'
    if dias > 120:   return 'MÉDIO',   'FFD700'
    if dias >= 91:   return 'ATENÇÃO', '90EE90'
    return 'OK', None

df[['urgencia', 'cor']] = df['dias_parado'].apply(
    lambda d: pd.Series(classificar(d))
)
parados = df[df['urgencia'] != 'OK'].copy()
parados = parados.sort_values('dias_parado', ascending=False)
```

---

## Passo 3 — Gerar relatório Excel

Produzir arquivo com **3 abas**:

### Aba 1: `PARADOS_PRIORIZADOS`
- Todos os processos com > 120 dias, ordenados por dias (maior → menor)
- Colunas fixas: Nº Processo | Dias Parado | Urgência | Última Movimentação | Fase | Classe | Responsável
- Colorir a linha inteira conforme a faixa de urgência
- Linha de totais no final por faixa

### Aba 2: `RESUMO_EXECUTIVO`
- Tabela pivot: contagem e % por faixa de urgência
- Breakdown por Fase Processual (se disponível)
- Breakdown por Responsável / Vara (se disponível)
- Total geral do acervo vs. total de parados

### Aba 3: `AÇÃO_IMEDIATA`
- Apenas os processos CRÍTICOS (> 365 dias)
- Coluna extra: `SUGESTÃO DE ATO` preenchida com texto padrão conforme fase
  (ver tabela de sugestões em `references/sugestoes_ato.md`)

### Cabeçalho e estilo:
```python
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Cabeçalho: azul escuro, texto branco, negrito
header_fill = PatternFill('solid', start_color='003366')
header_font = Font(bold=True, color='FFFFFF', size=11)

# Congelar primeira linha
sheet.freeze_panes = 'A2'

# Autofiltro
sheet.auto_filter.ref = sheet.dimensions

# Ajustar largura de colunas automaticamente
for col in sheet.columns:
    max_len = max(len(str(cell.value or '')) for cell in col)
    sheet.column_dimensions[get_column_letter(col[0].column)].width = min(max_len + 4, 40)
```

---

## Passo 4 — Resumo textual no chat

Após gerar o arquivo, apresentar no chat:

```
📊 ANÁLISE DE PROCESSOS PARADOS — [DATA]
══════════════════════════════════════════
Total do acervo analisado: XXX processos
Processos parados (> 120 dias): XXX (XX%)

🔴 CRÍTICO  (> 1 ano):   XX processos
🟠 ALTO     (8-12 meses): XX processos
🟡 MÉDIO    (4-8 meses):  XX processos
🟢 ATENÇÃO  (3-4 meses):  XX processos

Top 5 mais antigos:
  1. Proc. XXXXXXX — XXX dias parado — [fase]
  2. ...

⚡ AÇÃO IMEDIATA recomendada em XX processos críticos.
```

---

## Passo 5 — Entregar o arquivo

```python
# Salvar em /mnt/user-data/outputs/
output_path = '/mnt/user-data/outputs/processos_parados_YYYYMMDD.xlsx'
wb.save(output_path)
```

Chamar `present_files` com o caminho do arquivo gerado.

---

## Adaptações importantes

### Colunas com nomes diferentes
Se a planilha não tiver nomes padronizados, usar heurística:
- Data: qualquer coluna com "data", "dt", "mov", "andament", "ult"
- Número: qualquer coluna com "proc", "num", "nro", "numero", "autos"
- Se ainda ambíguo: mostrar as 5 primeiras colunas ao usuário e pedir confirmação

### Planilhas sem coluna de data
Se não houver data: informar ao usuário e sugerir que adicione a coluna antes de subir.

### Limiar personalizado
Se o usuário disser "parados há mais de 60 dias" ou "90 dias" ou "6 meses":
ajustar o limiar principal e reescalar as faixas proporcionalmente.

### Múltiplas abas na planilha original
Perguntar ao usuário qual aba contém os dados, ou processar todas e consolidar.

---

## Referências

- Para sugestões de atos por fase processual → `references/sugestoes_ato.md`
- Para formatação Excel avançada → SKILL.md da skill `xlsx`
