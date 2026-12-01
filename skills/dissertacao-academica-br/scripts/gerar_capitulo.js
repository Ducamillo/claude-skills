#!/usr/bin/env node
/**
 * gerar_capitulo.js — Gerador de capítulo da dissertação ENFAM em .docx ABNT
 *
 * Uso:
 *   node gerar_capitulo.js <arquivo-conteudo.json> <arquivo-saida.docx>
 *
 * Estrutura do JSON de entrada:
 * {
 *   "titulo_capitulo": "CAPÍTULO 2 — REFERENCIAL TEÓRICO: AGENTES DE IA E PROCESSO",
 *   "epigrafe": { "texto": "...", "autoria": "Autor (ano)" },        // opcional
 *   "secoes": [
 *     {
 *       "nivel": 2,                              // 2 = seção (ex: 2.1), 3 = subseção
 *       "numero": "2.1",
 *       "titulo": "Definição operacional de agente",
 *       "paragrafos": [
 *         { "tipo": "texto", "conteudo": "Parágrafo em prosa..." },
 *         { "tipo": "citacao_longa", "conteudo": "Citação direta longa..." },
 *         { "tipo": "vinheta", "conteudo": "Cena narrativa..." },
 *         { "tipo": "quadro", "titulo": "Quadro 1 — ...", "linhas": [["a","b"],["c","d"]], "fonte": "Elaboração do autor (2026)." }
 *       ]
 *     }
 *   ],
 *   "referencias_capitulo": [                    // opcional, se quiser lista por capítulo
 *     "SUSSKIND, Richard. Tomorrow's lawyers..."
 *   ]
 * }
 *
 * Saída: arquivo .docx em ABNT (Times New Roman 12, espaço 1,5, recuo 1,25 cm,
 *        margens 3-2-3-2 cm, A4, paginação canto superior direito).
 */

const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, AlignmentType, HeadingLevel,
  PageOrientation, Header, Footer, PageNumber, LevelFormat,
  Table, TableRow, TableCell, BorderStyle, WidthType, ShadingType,
  TabStopType, TabStopPosition, convertInchesToTwip
} = require('docx');

// ============================================================
// CONSTANTES ABNT/ENFAM
// ============================================================

// A4: 11906 x 16838 DXA (1440 DXA = 1 polegada)
const PAGE = {
  width: 11906,
  height: 16838,
  // ABNT: superior 3cm, inferior 2cm, esquerda 3cm, direita 2cm
  // 1 cm = 567 DXA aproximadamente (1440 / 2.54)
  marginTop: Math.round(3 * 567),       // ≈ 1701
  marginBottom: Math.round(2 * 567),    // ≈ 1134
  marginLeft: Math.round(3 * 567),      // ≈ 1701
  marginRight: Math.round(2 * 567)      // ≈ 1134
};

const FONT = "Times New Roman";
const SIZE_BODY = 24;        // 12pt (size é meio-ponto)
const SIZE_LONG_QUOTE = 20;  // 10pt
const SIZE_HEADING_1 = 24;   // ABNT pede negrito, mas mesmo tamanho
const SIZE_HEADING_2 = 24;
const SIZE_HEADING_3 = 24;
const SIZE_HEADING_4 = 24;

// Espaçamento 1,5: line = 360 (240 = simples, 360 = 1.5, 480 = duplo)
const LINE_15 = 360;
const LINE_SIMPLE = 240;

// Recuo de parágrafo 1,25 cm = 1.25 * 567 ≈ 709 DXA
const INDENT_PARAGRAPH = 709;
// Citação longa: recuo 4 cm da margem esquerda
const INDENT_LONG_QUOTE = Math.round(4 * 567); // ≈ 2268

// ============================================================
// CONSTRUTORES DE PARÁGRAFO
// ============================================================

function paragrafoTexto(texto) {
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    spacing: { line: LINE_15, after: 0 },
    indent: { firstLine: INDENT_PARAGRAPH },
    children: [
      new TextRun({ text: texto, font: FONT, size: SIZE_BODY })
    ]
  });
}

function paragrafoCitacaoLonga(texto) {
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    spacing: { line: LINE_SIMPLE, before: 240, after: 240 },
    indent: { left: INDENT_LONG_QUOTE },
    children: [
      new TextRun({ text: texto, font: FONT, size: SIZE_LONG_QUOTE })
    ]
  });
}

function paragrafoVinheta(texto) {
  // Vinheta: itálico discreto, recuo levemente maior, mesma fonte
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    spacing: { line: LINE_15, before: 240, after: 240 },
    indent: { firstLine: INDENT_PARAGRAPH },
    children: [
      new TextRun({ text: texto, font: FONT, size: SIZE_BODY, italics: true })
    ]
  });
}

function tituloCapitulo(texto) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1,
    alignment: AlignmentType.LEFT,
    spacing: { line: LINE_15, before: 480, after: 480 },
    children: [
      new TextRun({ text: texto.toUpperCase(), font: FONT, size: SIZE_HEADING_1, bold: true })
    ]
  });
}

function tituloSecao(numero, titulo, nivel) {
  let textRun;
  if (nivel === 2) {
    // 2.1 — Caixa baixa, negrito
    textRun = new TextRun({
      text: `${numero} ${titulo}`,
      font: FONT, size: SIZE_HEADING_2, bold: true
    });
  } else if (nivel === 3) {
    // 2.1.1 — Caixa baixa, negrito
    textRun = new TextRun({
      text: `${numero} ${titulo}`,
      font: FONT, size: SIZE_HEADING_3, bold: true
    });
  } else if (nivel === 4) {
    // 2.1.1.1 — Caixa baixa, itálico
    textRun = new TextRun({
      text: `${numero} ${titulo}`,
      font: FONT, size: SIZE_HEADING_4, italics: true
    });
  } else {
    textRun = new TextRun({
      text: `${numero} ${titulo}`,
      font: FONT, size: SIZE_BODY, bold: true
    });
  }

  const headingMap = {
    2: HeadingLevel.HEADING_2,
    3: HeadingLevel.HEADING_3,
    4: HeadingLevel.HEADING_4
  };

  return new Paragraph({
    heading: headingMap[nivel] || HeadingLevel.HEADING_2,
    alignment: AlignmentType.LEFT,
    spacing: { line: LINE_15, before: 360, after: 240 },
    children: [textRun]
  });
}

function paragrafoEpigrafe(texto, autoria) {
  return [
    new Paragraph({
      alignment: AlignmentType.RIGHT,
      spacing: { line: LINE_SIMPLE, after: 120 },
      indent: { left: Math.round(7 * 567) }, // recuo bem à direita
      children: [
        new TextRun({ text: `"${texto}"`, font: FONT, size: SIZE_LONG_QUOTE, italics: true })
      ]
    }),
    new Paragraph({
      alignment: AlignmentType.RIGHT,
      spacing: { line: LINE_SIMPLE, after: 480 },
      indent: { left: Math.round(7 * 567) },
      children: [
        new TextRun({ text: autoria, font: FONT, size: SIZE_LONG_QUOTE })
      ]
    })
  ];
}

function tituloQuadro(titulo) {
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { line: LINE_SIMPLE, before: 240, after: 120 },
    children: [
      new TextRun({ text: titulo, font: FONT, size: SIZE_LONG_QUOTE, bold: true })
    ]
  });
}

function fonteQuadro(fonte) {
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { line: LINE_SIMPLE, before: 60, after: 240 },
    children: [
      new TextRun({ text: `Fonte: ${fonte}`, font: FONT, size: SIZE_LONG_QUOTE })
    ]
  });
}

function montarQuadro(linhas) {
  // largura útil = 11906 - 1701 - 1134 = 9071 DXA
  const larguraTotal = 9071;
  const numCols = linhas[0].length;
  const larguraCol = Math.floor(larguraTotal / numCols);
  const colWidths = Array(numCols).fill(larguraCol);

  const border = { style: BorderStyle.SINGLE, size: 4, color: "000000" };
  const borders = { top: border, bottom: border, left: border, right: border };

  const rows = linhas.map((linha, idx) => {
    return new TableRow({
      children: linha.map(celula => {
        return new TableCell({
          borders,
          width: { size: larguraCol, type: WidthType.DXA },
          margins: { top: 80, bottom: 80, left: 120, right: 120 },
          shading: idx === 0 ? { fill: "DDDDDD", type: ShadingType.CLEAR } : undefined,
          children: [
            new Paragraph({
              alignment: AlignmentType.LEFT,
              spacing: { line: LINE_SIMPLE },
              children: [
                new TextRun({
                  text: celula,
                  font: FONT,
                  size: SIZE_LONG_QUOTE,
                  bold: idx === 0
                })
              ]
            })
          ]
        });
      })
    });
  });

  return new Table({
    width: { size: larguraTotal, type: WidthType.DXA },
    columnWidths: colWidths,
    rows: rows
  });
}

function tituloReferencias() {
  return new Paragraph({
    alignment: AlignmentType.LEFT,
    spacing: { line: LINE_15, before: 720, after: 360 },
    children: [
      new TextRun({
        text: "REFERÊNCIAS",
        font: FONT, size: SIZE_HEADING_1, bold: true
      })
    ]
  });
}

function referenciaItem(texto) {
  return new Paragraph({
    alignment: AlignmentType.LEFT,
    spacing: { line: LINE_SIMPLE, after: 240 },
    children: [
      new TextRun({ text: texto, font: FONT, size: SIZE_BODY })
    ]
  });
}

// ============================================================
// MONTAGEM DO DOCUMENTO
// ============================================================

function gerarDocumento(conteudo) {
  const children = [];

  // Título do capítulo
  children.push(tituloCapitulo(conteudo.titulo_capitulo));

  // Epígrafe (se houver)
  if (conteudo.epigrafe && conteudo.epigrafe.texto) {
    children.push(...paragrafoEpigrafe(conteudo.epigrafe.texto, conteudo.epigrafe.autoria || ""));
  }

  // Seções
  for (const secao of conteudo.secoes) {
    if (secao.titulo) {
      children.push(tituloSecao(secao.numero || "", secao.titulo, secao.nivel || 2));
    }

    for (const para of (secao.paragrafos || [])) {
      switch (para.tipo) {
        case "texto":
          children.push(paragrafoTexto(para.conteudo));
          break;
        case "citacao_longa":
          children.push(paragrafoCitacaoLonga(para.conteudo));
          break;
        case "vinheta":
          children.push(paragrafoVinheta(para.conteudo));
          break;
        case "quadro":
          if (para.titulo) children.push(tituloQuadro(para.titulo));
          if (para.linhas) children.push(montarQuadro(para.linhas));
          if (para.fonte) children.push(fonteQuadro(para.fonte));
          break;
        default:
          children.push(paragrafoTexto(para.conteudo || ""));
      }
    }
  }

  // Referências
  if (conteudo.referencias_capitulo && conteudo.referencias_capitulo.length > 0) {
    children.push(tituloReferencias());
    for (const ref of conteudo.referencias_capitulo) {
      children.push(referenciaItem(ref));
    }
  }

  // Documento
  const doc = new Document({
    styles: {
      default: { document: { run: { font: FONT, size: SIZE_BODY } } },
      paragraphStyles: [
        {
          id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: FONT, size: SIZE_HEADING_1, bold: true },
          paragraph: { spacing: { before: 480, after: 360, line: LINE_15 }, outlineLevel: 0 }
        },
        {
          id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: FONT, size: SIZE_HEADING_2, bold: true },
          paragraph: { spacing: { before: 360, after: 240, line: LINE_15 }, outlineLevel: 1 }
        },
        {
          id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: FONT, size: SIZE_HEADING_3, bold: true },
          paragraph: { spacing: { before: 240, after: 240, line: LINE_15 }, outlineLevel: 2 }
        },
        {
          id: "Heading4", name: "Heading 4", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: FONT, size: SIZE_HEADING_4, italics: true },
          paragraph: { spacing: { before: 240, after: 240, line: LINE_15 }, outlineLevel: 3 }
        }
      ]
    },
    sections: [{
      properties: {
        page: {
          size: { width: PAGE.width, height: PAGE.height },
          margin: {
            top: PAGE.marginTop,
            right: PAGE.marginRight,
            bottom: PAGE.marginBottom,
            left: PAGE.marginLeft
          }
        }
      },
      headers: {
        default: new Header({
          children: [
            new Paragraph({
              alignment: AlignmentType.RIGHT,
              children: [
                new TextRun({
                  font: FONT,
                  size: SIZE_LONG_QUOTE,
                  children: [PageNumber.CURRENT]
                })
              ]
            })
          ]
        })
      },
      children: children
    }]
  });

  return doc;
}

// ============================================================
// CLI
// ============================================================

function main() {
  const args = process.argv.slice(2);
  if (args.length < 2) {
    console.error("Uso: node gerar_capitulo.js <conteudo.json> <saida.docx>");
    process.exit(1);
  }
  const [arquivoConteudo, arquivoSaida] = args;

  const raw = fs.readFileSync(arquivoConteudo, 'utf-8');
  const conteudo = JSON.parse(raw);

  const doc = gerarDocumento(conteudo);
  Packer.toBuffer(doc).then(buffer => {
    fs.writeFileSync(arquivoSaida, buffer);
    console.log(`✓ Capítulo gerado: ${arquivoSaida}`);
  }).catch(err => {
    console.error("Erro ao gerar docx:", err);
    process.exit(1);
  });
}

if (require.main === module) {
  main();
}

module.exports = { gerarDocumento };
