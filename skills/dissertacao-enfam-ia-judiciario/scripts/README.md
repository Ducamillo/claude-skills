# scripts/ — Geradores

## gerar_capitulo.js

Gera um capítulo da dissertação em `.docx` formatado em ABNT/ENFAM:
- Papel A4
- Margens 3-2-3-2 cm (sup-inf-esq-dir)
- Times New Roman 12pt no corpo
- Espaçamento 1,5 entre linhas
- Recuo 1,25 cm na primeira linha do parágrafo
- Citação longa: recuo 4 cm, fonte 10pt, espaço simples
- Paginação no canto superior direito
- Títulos de capítulo em caixa-alta, negrito
- Subtítulos em caixa baixa, negrito
- Quadros formatados ABNT

### Pré-requisito

```bash
npm install -g docx
```

### Uso

```bash
node gerar_capitulo.js <conteudo.json> <saida.docx>
```

### Estrutura do JSON

```json
{
  "titulo_capitulo": "CAPÍTULO 2 — REFERENCIAL TEÓRICO",
  "epigrafe": {
    "texto": "Citação curta que abre o capítulo.",
    "autoria": "Autor (ano, p. xx)"
  },
  "secoes": [
    {
      "nivel": 2,
      "numero": "2.1",
      "titulo": "Definição operacional de agente",
      "paragrafos": [
        {
          "tipo": "texto",
          "conteudo": "Parágrafo em prosa acadêmica..."
        },
        {
          "tipo": "citacao_longa",
          "conteudo": "Citação direta longa (>3 linhas), sem aspas, recuo 4 cm..."
        },
        {
          "tipo": "vinheta",
          "conteudo": "Cena narrativa em itálico, com função de gancho..."
        },
        {
          "tipo": "quadro",
          "titulo": "Quadro 1 — Tipos de IA aplicados ao Judiciário",
          "linhas": [
            ["Tipo", "Função", "Exemplo"],
            ["Preditiva", "Classifica", "Vitor (STF)"],
            ["Generativa", "Produz texto", "LLM minutando"],
            ["Agêntica", "Orquestra ações", "Agente sobre PJe"]
          ],
          "fonte": "Elaboração do autor (2026), com base em Russell e Norvig (2021)."
        }
      ]
    },
    {
      "nivel": 3,
      "numero": "2.1.1",
      "titulo": "Subseção",
      "paragrafos": [
        { "tipo": "texto", "conteudo": "..." }
      ]
    }
  ],
  "referencias_capitulo": [
    "RUSSELL, Stuart; NORVIG, Peter. Artificial intelligence: a modern approach. 4. ed. Pearson, 2021.",
    "SUSSKIND, Richard. Tomorrow's lawyers. 3. ed. Oxford: OUP, 2023."
  ]
}
```

### Tipos de parágrafo

| Tipo | Quando usar |
|---|---|
| `texto` | Prosa corrente — padrão da dissertação |
| `citacao_longa` | Citações diretas com mais de 3 linhas |
| `vinheta` | Quadros narrativos curtos (cenas etnográficas) |
| `quadro` | Tabelas/quadros estruturados com título e fonte |

### Validação

Após gerar, valide com:

```bash
python /mnt/skills/public/docx/scripts/office/validate.py saida.docx
```
