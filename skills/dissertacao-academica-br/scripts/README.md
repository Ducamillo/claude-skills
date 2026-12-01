# scripts/ — Gerador de capítulo .docx ABNT

## gerar_capitulo.js

Gera um capítulo da dissertação em `.docx` formatado em ABNT:
- Papel A4
- Margens 3-2-3-2 cm (sup-inf-esq-dir)
- Times New Roman 12pt no corpo
- Espaçamento 1,5 entre linhas
- Recuo 1,25 cm na primeira linha do parágrafo
- Citação longa: recuo 4 cm, fonte 10pt, espaço simples
- Paginação no canto superior direito
- Títulos de capítulo em caixa-alta, negrito
- Subtítulos em caixa baixa, negrito (níveis 2, 3) e itálico (nível 4)
- Quadros formatados ABNT com título acima e fonte abaixo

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
      "titulo": "Título da seção",
      "paragrafos": [
        {
          "tipo": "texto",
          "conteudo": "Parágrafo em prosa acadêmica..."
        },
        {
          "tipo": "citacao_longa",
          "conteudo": "Citação direta com mais de 3 linhas, sem aspas, recuada 4 cm..."
        },
        {
          "tipo": "vinheta",
          "conteudo": "Cena narrativa em itálico, com função de gancho..."
        },
        {
          "tipo": "quadro",
          "titulo": "Quadro 1 — Título do quadro",
          "linhas": [
            ["Cabeçalho 1", "Cabeçalho 2", "Cabeçalho 3"],
            ["Conteúdo 1", "Conteúdo 2", "Conteúdo 3"],
            ["Conteúdo A", "Conteúdo B", "Conteúdo C"]
          ],
          "fonte": "Elaboração do autor (2026), com base em [referência]."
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
    "AUTOR, Sobrenome. Obra. Cidade: Editora, ano.",
    "OUTRO, Sobrenome. Outra obra. Cidade: Editora, ano."
  ]
}
```

### Tipos de parágrafo disponíveis

| Tipo | Quando usar |
|---|---|
| `texto` | Prosa acadêmica corrente — padrão |
| `citacao_longa` | Citações diretas com mais de 3 linhas |
| `vinheta` | Quadros narrativos curtos (cenas etnográficas, ilustrações) |
| `quadro` | Tabelas/quadros estruturados com título e fonte |

### Validação

Após gerar, valide com:

```bash
python /mnt/skills/public/docx/scripts/office/validate.py saida.docx
```
