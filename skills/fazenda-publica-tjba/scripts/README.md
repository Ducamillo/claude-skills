# Scripts

- `pdftext` — extrai texto de PDF com PDFKit (macOS), sem dependências. Uso: `./pdftext arquivo.pdf > saida.txt`. Recompilar se necessário: `swiftc -O pdftext.swift -o pdftext`.
- `gerar_docx.py` — converte minuta .md em .docx (Times New Roman 12, 1,5, justificado) com o `textutil` do macOS. Uso: `python3 -I gerar_docx.py minuta.md saida.docx`.
