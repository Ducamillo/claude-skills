---
name: acompanhamento-processos-fases
description: "Organizar e acompanhar vários processos de adesão, ACT ou contratação, cada um em uma fase diferente, de forma semiautomatizada: gerar planilha Excel com fases, situação, alertas de processo parado e painel; atualizar a planilha a partir da análise de um processo; listar processos parados e pendências; estruturar a pasta do projeto e a pasta de normativos; preparar carga para o Sistema Hub. Dispara em \"acompanhar processos\", \"controle de adesões\", \"planilha de processos\", \"em que fase está\", \"processos parados\", \"organizar pasta do projeto\", \"pasta de normativos\", \"Sistema Hub\", \"relatório para a gestão\"."
---

# Acompanhamento de processos por fase

Objetivo: trocar o controle manual em Excel por uma planilha com fases padronizadas, alertas automáticos e painel, sem depender de sistema novo. A planilha é compatível com lançamento posterior no **Sistema Hub** (ver §4).

## 1. Fases-padrão (adesão a ACT / termo de adesão)

Definições, responsáveis típicos e saídas esperadas em `references/fases.md`. Resumo:

01 Manifestação de interesse → 02 Recebimento e triagem de documentos → 03 Análise documental e elegibilidade → 04 Análise técnica → 05 Análise jurídica → 06 Ajustes e negociação da minuta → 07 Aprovação da autoridade → 08 Assinatura → 09 Publicação do extrato → 10 Implementação / integração técnica → 11 Monitoramento e renovação.

Contratações de TIC usam as mesmas colunas; adapte os nomes das fases se o usuário preferir (edite a lista na aba `Parametros`).

## 2. Gerar a planilha

Requer `openpyxl` (`pip3 install openpyxl`). Se não estiver instalado, avise o usuário e ofereça instalar em ambiente virtual; não instale globalmente sem pedir.

```bash
python3 ~/.claude/skills/acompanhamento-processos-fases/scripts/planilha_processos.py gerar ~/Downloads/acompanhamento-adesoes.xlsx
```

Use `--exemplos` para ver 3 linhas **fictícias** (apague antes de usar de verdade).

Abas: **Processos** (menus suspensos, datas, “dias sem movimentação”, alerta OK/ATENÇÃO/PARADO, prazo vencido em vermelho), **Painel** (totais por fase e situação), **Parametros** (limites de dias e listas).

## 3. Rotina de uso

1. Depois de cada análise (`analise-processo-administrativo`), gere a **linha para a planilha**: `Nº processo | parceiro | fase | situação | pendência | próximo passo | responsável`. Pergunte ao usuário se quer que você lance na planilha (edite com `openpyxl` ou entregue a linha pronta para colar). Nunca sobrescreva a planilha do usuário sem confirmar; trabalhe numa cópia.
2. **Lista de parados** (a cada semana):

   ```bash
   python3 ~/.claude/skills/acompanhamento-processos-fases/scripts/planilha_processos.py parados caminho/da/planilha.xlsx --dias 30
   ```
3. **Resumo por fase**:

   ```bash
   python3 ~/.claude/skills/acompanhamento-processos-fases/scripts/planilha_processos.py resumo caminho/da/planilha.xlsx
   ```
4. Com a lista, redija a **mensagem de cobrança** de cada pendência (curta, com o documento exato que falta, prazo e a quem responder) e, se pedido, o **resumo semanal para a gestão** (3 linhas por processo parado, 1 linha por processo normal).

## 4. Pasta do projeto e pasta de normativos

Estrutura sugerida (crie só se o usuário pedir, mostrando antes o que será criado):

```
Projeto-<nome>/
  00-normativos/            leis, decretos, portarias, instruções normativas, referenciais, modelos AGU
    _indice.md              tabela: norma | assunto | vigência conferida em | link/arquivo
  01-modelos/               ACT-padrão, termo de adesão, minuta de contrato, checklists
  02-processos/
    <nº-SEI>-<parceiro>/    manifestacoes/ documentos-parceiro/ minutas/ analises/ comunicacoes/
  03-acompanhamento/        planilha, relatórios semanais
  04-referencias-tecnicas/  notas da TI, diagramas, glossário
```

Mantenha o `_indice.md` atualizado: ele é a fonte que as outras skills consultam para não citar norma de memória.

## 5. Sistema Hub (carga manual ou futura automação)

O Hub hoje serve para registrar processos e acompanhar o trabalho da gestão, sem automação. Mantenha na planilha as mesmas colunas lançadas lá (ID, nº do processo, parceiro, fase, situação, responsável, próximo passo) para que o lançamento seja copiar-e-colar e, no futuro, importação em lote (CSV). Antes de propor automação com o Hub, pergunte ao colega programador se há API ou importação e como é a autenticação; **não** guarde credenciais em arquivos nem as digite em nome do usuário.

## 6. Regras

- Dados de pessoas físicas (e-mails, telefones) não vão para a planilha compartilhada; use cargo/setor.
- Datas sempre em formato brasileiro; “última movimentação” é a data do último ato **no processo**, não do e-mail.
- Se o usuário trabalha com dezenas de processos, sugira filtrar por `Alerta = PARADO` e por `Risco = Alto` primeiro.
