# Fluxo no PJe e passagem de trabalho entre os cinco agentes

## Linha de montagem

```
        PJe aberto e logado no Chrome (login feito pelo juiz)
                       │
   ┌───────────────────┼───────────────────┐
   ▼                   ▼                   ▼
gabinete-decisoes  gabinete-sentencas  gabinete-despachos      (1, 2, 3: leem o processo e minutam)
   └───────────────────┼───────────────────┘
                       ▼  ~/Gabinete/minutas/*.md  (status: rascunho)
               gabinete-revisor                                (4: revisa, corrige, marca risco)
                       ▼  ~/Gabinete/revisadas/*.md (status: revisada)
            gabinete-tpu-assinatura                            (5: modelo, TPU, salvar, enviar à assinatura)
                       ▼  ~/Gabinete/enviadas/*.md (status: aguardando-assinatura)
                    JUIZ confere e assina
```

Nenhum agente assina. O ato só vira ato do juiz quando ele assina no PJe.

## Pastas

| Pasta | Conteúdo |
|---|---|
| `~/Gabinete/minutas/` | saída dos agentes 1, 2 e 3 (`.md` com cabeçalho de controle e `.docx`) |
| `~/Gabinete/revisadas/` | saída do agente 4 |
| `~/Gabinete/enviadas/` | saída do agente 5 depois de enviar à assinatura |
| `~/Gabinete/relatorios/` | relatório de cada rodada (lote) |
| `~/Gabinete/corpus/` | modelos do juiz |
| `~/Gabinete/contexto-regional.md` | contexto aprovado pelo juiz |

## Nome do arquivo e cabeçalho de controle

Arquivo: `<numero-CNJ-sem-pontuacao>__<tipo>__v<n>.md`, ex.: `00012345620268050000__sentenca__v1.md`.

Todo arquivo começa com este cabeçalho (YAML). Cada agente atualiza só os seus campos.

```yaml
---
processo: "0001234-56.2026.8.05.0000"
tipo: sentenca            # sentenca | decisao | despacho
vara: "Vara dos Feitos de Relações de Consumo, Cíveis e Comerciais de Ubatã"
reu_preso: sim            # sim | nao | n/d   (prioridade)
status: rascunho          # rascunho | revisada | devolvida | aguardando-assinatura | bloqueada
autor: gabinete-sentencas
modelo_pje: "Sentença"            # preenchido pelo agente 5
movimento_tpu: ""                 # preenchido pelo agente 4 (sugestão) e conferido pelo agente 5
alertas: []                       # ex.: ["ALERTA VERMELHO: tráfico privilegiado"]
pendencias: []                    # [CONFERIR] e [VERIFICAR] que sobraram
revisoes: 0
---
```

Ordem de prioridade na fila: réu preso primeiro; depois prazo mais curto; depois ordem de conclusão.

## Como os agentes usam o navegador

Ferramentas do Claude in Chrome (`mcp__claude-in-chrome__*`). Primeiro `tabs_context_mcp` para achar a aba do PJe do juiz. Usar a aba que ele já abriu e autenticou.

- **Agentes 1, 2, 3 e 4 só leem.** Navegar, rolar, abrir documentos dos autos, ler o texto (`get_page_text`, `read_page`, `find`). Não clicam em botões que alterem o processo (juntar, movimentar, assinar, excluir, protocolar).
- **Agente 5 escreve**, mas só na tarefa de minuta do juiz: abre o modelo, cola o texto, escolhe o movimento, salva e envia para assinatura.
- Não baixar arquivos (a leitura é na tela). Se for indispensável baixar, pedir ao juiz com nome, origem e tamanho.
- Não resolver CAPTCHA, não digitar senha, não usar certificado ou token. Se o PJe pedir login, parar e avisar.
- Pop-ups, janelas novas e abas extras do PJe: abrir com `tabs_create_mcp` quando necessário e fechar ao terminar.

### Encontrar o processo
1. Número CNJ informado: usar "Consulta processual" do PJe do juiz (menu do magistrado) e abrir os autos digitais.
2. "Pegue os próximos": usar o **Painel do magistrado**, tarefas como "Minutar sentença/Minutar decisão/Minutar despacho" ou "Conclusos para ...". Pegar até **5 processos por rodada** (ou o número que o juiz disser), réu preso primeiro. Anotar o número e a tarefa.
3. Os nomes exatos de menus e botões variam por versão do PJe do TJBA. Na primeira execução, o agente tira capturas de tela, anota os nomes reais em `~/Gabinete/relatorios/mapa-pje.md` e reutiliza nas rodadas seguintes. Não presumir nome de botão que não viu.

### Ler os autos
Abrir a linha do tempo, começar pela denúncia/inicial, decisões, resposta à acusação, audiências (mídias: registrar apenas o que estiver transcrito ou em ata; se o depoimento só existe em áudio/vídeo e não há transcrição, marcar `[CONFERIR MÍDIA ID ...]`), laudos, certidões de antecedentes, alegações finais. Anotar o ID de cada peça citada.

### Salvar e enviar à assinatura (só agente 5)
Há dois botões que nunca podem ser acionados: **Assinar** (qualquer variante) e qualquer coisa que peça certificado, token, PIN ou senha. O último clique do agente é o que encaminha o documento à tarefa de assinatura do magistrado. Se a tela só oferecer "Assinar", o agente para e avisa.

## Parada obrigatória e reporte

O agente interrompe o ato e avisa o juiz quando: o PJe pedir login ou CAPTCHA; faltar peça essencial; houver dúvida real sobre a competência ou sobre qual ato é devido; o processo for de segredo de justiça em que o juiz não tenha acesso; a tela for diferente do esperado e o próximo clique puder alterar algo de forma irreversível.

## Privacidade

Pesquisa jurídica na web só por tese e norma ("tráfico privilegiado requisitos § 4º"), nunca com nome de parte, número de processo, CPF ou endereço. Nada do processo é enviado a serviço externo. Os arquivos ficam em `~/Gabinete`.
