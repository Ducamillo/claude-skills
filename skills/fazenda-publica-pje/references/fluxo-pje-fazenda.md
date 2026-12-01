# Fluxo no PJe/TJBA para Fazenda Pública (salvar, TPU, encaminhar à assinatura)

Base: mapa da interface observado em 18/11/2026 no perfil criminal (`~/Gabinete/relatorios/mapa-pje.md`), PJe 2.10.0.0, https://pje.tjba.jus.br/pje/. O perfil da Fazenda (6ª e 7ª Varas, "Juiz Auxiliar") **ainda não foi mapeado**: nomes de tarefas, modelos e botões podem diferir. Não presuma nome de botão que não viu; descreva o que encontrou no relatório.

## Perfil e processo

1. Use a aba do PJe que o juiz já abriu e autenticou. Perfil ativo deve ser **"6ª V DA FAZENDA PÚBLICA DE SALVADOR / Juiz Auxiliar"** ou **"7ª V ... / Juiz Auxiliar"**. **Não troque de perfil sozinho**: se o ativo for outro, peça ao juiz.
2. Painel do usuário → tarefas do magistrado (ex.: "Minutar decisão/despacho/sentença", "Conclusos para ..."), ou menu → Processo → Pesquisar → Processo, pelo número CNJ. Confirme **número, vara e classe** na tela antes de qualquer escrita.
3. Clique no cartão do processo → painel da tarefa: botão **Autos** (abre os autos digitais em nova aba), **Encaminhar para...** (movimenta a tarefa), etiquetas, histórico. O formulário da minuta traz **Tipo do Documento**, **Modelo**, editor **Minuta**, **Anexos**, **SALVAR** e **DESCARTAR ALTERAÇÕES**.

## Ler os autos

Autos digitais: linha do tempo à esquerda (mais recente no alto; filtros por tipo, ID, período), visualizador à direita. `get_page_text` lê a linha do tempo, **não** o conteúdo de PDF; para PDF use a busca do leitor embutido (lupa) ou role e leia por captura. Autos desmembrados podem vir como um PDF grande em ordem decrescente (capa, índice com ID, depois os documentos). Leia na ordem: inicial, decisões anteriores, informações/contestação/impugnação, réplica, parecer do MP, provas, última petição. Registre o **ID de cada peça** citada. Não clique em "Juntar documentos", "Retificar Autuação" nem "Download autos". Mídia sem transcrição: `[CONFERIR MÍDIA ID ...]`.

## Salvar, lançar TPU, encaminhar (somente depois de o ato estar pronto)

1. **Tipo do Documento** e **Modelo** corretos (ver `formatacao-pje.md`, seção "Modelo de documento no PJe"). Se mais de um modelo for plausível e o juiz não indicou, pergunte.
2. **Inserir o texto** formatado (Arial tamanho 5 = 18pt no editor do PJe, justificado, 1,5, citações com recuo de 3 cm, data e nome centralizados) e **conferir na tela**.
3. **Movimento TPU**: consulte `tpu-fazenda.md`; selecione pelo **nome** que o PJe mostrar e confira que o código coincide; preencha complementos exigidos. Se o PJe lançar sozinho movimento equivalente, não duplique. Se o código não existir no PJe, escolha o mais específico disponível e avise.
4. **Variáveis da tarefa** (campos do formulário que não são o texto, como "Expedir mandado de citação", prazo de vista ao MP/PGE): só preencha quando a minuta determinar exatamente isso; na dúvida, deixe em branco e pergunte.
5. **SALVAR**. Aguarde a confirmação e reabra o documento para conferir que gravou completo.
6. **Encaminhar para assinatura**: use somente a transição/botão que leva o ato à **tarefa de assinatura do magistrado** (por exemplo "Encaminhar para..." com o destino de assinatura). **Nunca** "Assinar" (qualquer variante), nunca certificado, token, PIN ou senha. Se a tela só oferecer "Assinar", pare e avise. Confirme na tela que o processo foi para a tarefa de assinatura.

## Parada obrigatória (avise o juiz e não grave nada irreversível)

PJe pede login ou CAPTCHA; faltam peças essenciais; dúvida real sobre competência (Juizado da Fazenda, Varas de Execução Fiscal) ou sobre qual ato é devido; processo em segredo de justiça sem acesso; perfil errado; tela diferente do esperado e o próximo clique pode alterar algo; **tema repetitivo/repercussão geral com suspensão nacional** que impõe sobrestamento (decidir com o juiz se minuta o sobrestamento); marcadores pendentes no texto (ver abaixo).

## Porta de entrada para enviar à assinatura

Se o texto ainda tiver `[CONFERIR`, `[VERIFICAR` ou `[DECISÃO DO JUIZ`, ou se o movimento TPU não puder ser confirmado, **salve mas não encaminhe**: o juiz não deve assinar às cegas um ato com pendência. Diga no relatório o que falta. Se o juiz responder expressamente "envie mesmo assim", encaminhe e registre isso no relatório.

## Relatório final (tabela)

| Processo | Vara | Ato | Modelo PJe | Movimento TPU (nome e código) | Situação | Pendências / pontos de atenção |
|---|---|---|---|---|---|---|

Situações: **aguardando assinatura**, **salvo, não enviado (motivo)**, **bloqueado (motivo)**. Inclua o quadro de precedentes consultados (ver `pesquisa-jurisprudencial.md`) e os nomes reais de tarefas, modelos e botões vistos no perfil da Fazenda, para o mapa do PJe.
