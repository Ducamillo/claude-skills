# Formatação do ato e inserção no editor do PJe

## Padrão do juiz (fixo)

| Item | Regra |
|---|---|
| Fonte e tamanho | **Arial**, em todo o ato (títulos, citações, fecho). **No editor do PJe: tamanho "5" da lista de tamanhos (= 18pt)**, que é o que o juiz chama de "Arial 14" (confirmado por ele em 01/12/2026). No .docx de conferência o script usa 14pt. |
| Alinhamento | **Justificado** em todos os parágrafos do corpo |
| Espaçamento entre linhas | **1,5** |
| Citações de jurisprudência (e de lei, se transcritas) | **recuo esquerdo de 3 cm**, justificado, entre aspas, com a fonte entre parênteses ao final |
| Data e nome do juiz | **centralizados**: linha 1 `Salvador/BA, data da assinatura eletrônica.`; linha 2 nome em negrito; linha 3 cargo |
| Títulos (I. RELATÓRIO etc.) | negrito, alinhados à esquerda; título do ato (DECISÃO/SENTENÇA/DESPACHO) negrito centralizado |
| Cabeçalho (brasão, vara, processo, partes) | vem do **modelo do PJe**; não digite, não duplique |

Fecho (modelo):

```
:: Salvador/BA, data da assinatura eletrônica.
:: **CARLOS EDUARDO DA SILVA CAMILLO**
:: Juiz de Direito Auxiliar
```
Em Ubatã: `Ubatã/BA, ...` e `Juiz de Direito`. Confirme o cargo do fecho com o perfil/vara dos autos; se estiver em dúvida, pergunte.

## Convenções de marcação da minuta (.md)

`# ` título centralizado em negrito; `## ` título em negrito à esquerda; `> ` citação (recuo de 3 cm); `:: ` parágrafo centralizado; `- ` item de lista; `**negrito**`, `*itálico*`. Cada linha é um parágrafo. Exemplo de citação:

```
Nesse sentido, a tese firmada pelo Superior Tribunal de Justiça:

> "[tese literal conforme a fonte]." (STJ, Tema Repetitivo n. [N], [REsp n.], Rel. Min. [nome], [órgão], j. [dd/mm/aaaa]).
```

Vira .docx e HTML com o script (Claude Code):

```bash
python3 -I ~/.claude/skills/fazenda-publica-pje/scripts/gerar_ato.py "<minuta.md>" --docx "<saida.docx>" --html "<saida.html>"
```

O .docx é para conferência/arquivo; o **HTML** é o que se insere no editor do PJe.

## Inserção no editor do PJe (extensão do Chrome ou Claude Code com Chrome)

O editor "Minuta" do PJe é um editor de texto rico (barra com negrito, itálico, listas, tabela, fonte, tamanho). Teclar texto puro perde a formatação; por isso a ordem de tentativa é:

1. **Preferida: injetar HTML no editor.** Com `javascript_tool`, descubra o editor: `typeof CKEDITOR` e `Object.keys(CKEDITOR.instances)` (o editor pode estar dentro de iframe; se `CKEDITOR` não existir, tente `document.querySelector('iframe')` e `contentDocument.body`). Se existir, `CKEDITOR.instances[<nome>].setData(<html>)` com o HTML do ato, **preservando o cabeçalho/rodapé do modelo**: leia antes `getData()`, mantenha o que for do modelo (cabeçalho, brasão, rodapé) e substitua só o corpo. [Não confirmado no PJe/TJBA: testar na primeira vez e anotar no relatório.]
2. **Digitar e formatar pela barra.** Clique no corpo do editor, selecione o corpo do modelo, digite o texto (parágrafos separados por Enter), depois: selecionar tudo do corpo → fonte **Arial**, tamanho **5 (18pt)** na lista do editor, **justificar**; entrelinhas 1,5 pelo botão de espaçamento se existir; citações: selecionar o parágrafo e aplicar **recuo** (botão "aumentar recuo") até ~3 cm (cada clique costuma valer ~1 cm a 1,27 cm: confira visualmente e pela régua); data e nome: **centralizar**.
3. **Colar HTML.** Se houver como abrir o HTML gerado numa aba do Chrome (por exemplo `file:///...saida.html`), selecione tudo, copie e cole no editor (Ctrl/Cmd+V). O filtro do editor pode remover `margin-left`/`line-height`; confira o resultado.

**Depois de inserir, sempre confirme na tela** (rolando o editor ou com `get_page_text`/captura): primeira e última linha presentes; fonte Arial tamanho 5 (18pt); texto justificado; citações com recuo de ~3 cm; data e nome centralizados; listas intactas; cabeçalho do modelo preservado e sem duplicidade. Se o filtro do editor removeu o recuo ou o espaçamento, aplique pela barra de ferramentas; se não for possível, **avise o juiz** e diga exatamente o que ficou diferente do padrão.

## Modelo de documento no PJe

Tipo do documento: **Decisão**, **Despacho** ou **Sentença** conforme o ato. Modelo: o modelo padrão do juízo para esse tipo. Os modelos da Fazenda Pública de Salvador (6ª e 7ª Varas) **ainda não foram mapeados**: na primeira execução, abra a lista de modelos só para ver (sem selecionar para gravar), anote os nomes e pergunte ao juiz qual usar. Não escolha por palpite quando houver mais de um plausível.
