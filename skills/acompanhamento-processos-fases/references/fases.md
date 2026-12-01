# Fases do processo de adesão a ACT / termo de adesão

Ajuste os nomes e os responsáveis à realidade do órgão. “Saída” é o que precisa existir nos autos para passar à fase seguinte.

| # | Fase | O que acontece | Responsável típico | Saída (marco) |
|---|---|---|---|---|
| 01 | Manifestação de interesse | Empresa manifesta interesse (muitas vezes por e-mail) | Coordenação / área de parcerias | E-mail juntado ao processo; processo autuado |
| 02 | Recebimento e triagem de documentos | Envio de documentos societários, representação, ponto focal, DPO | Secretaria / parcerias | Lista de documentos conferida; pendências comunicadas |
| 03 | Análise documental e elegibilidade | Confere representação, impedimentos, critérios de adesão | Parcerias + jurídico | Checklist C preenchido; parceiro elegível ou não |
| 04 | Análise técnica | Viabilidade de integração, segurança, dados, capacidade | TI / Diretoria tecnológica | Manifestação técnica; respostas às perguntas do glossário |
| 05 | Análise jurídica | Natureza do instrumento, minuta, LGPD, riscos | Jurídico | Manifestação jurídica (apto / ressalvas / não apto) |
| 06 | Ajustes e negociação da minuta | Devolutivas do parceiro; desvios do padrão | Jurídico + parcerias | Minuta final ou justificativa de desvio; isonomia preservada |
| 07 | Aprovação da autoridade | Despacho de autorização | Autoridade competente | Despacho/decisão nos autos |
| 08 | Assinatura | Assinatura eletrônica das duas partes | Autoridade + representante | Termo assinado nos autos |
| 09 | Publicação do extrato | Extrato no diário oficial / transparência | Secretaria | Comprovante de publicação |
| 10 | Implementação / integração técnica | Ativação, testes, treinamento, ponto focal | TI + parceiro | Relatório de implantação / aceite |
| 11 | Monitoramento e renovação | Indicadores, reuniões, vigência, renovação, denúncia | Gestão do projeto | Relatórios periódicos; renovação tempestiva |

## SLAs sugeridos (ajuste)

| Fase | ATENÇÃO após | PARADO após |
|---|---|---|
| 01–03 | 7 dias | 15 dias |
| 04–05 | 15 dias | 30 dias |
| 06 | 15 dias | 30 dias |
| 07–09 | 10 dias | 20 dias |
| 10–11 | 30 dias | 60 dias |

A planilha usa limites únicos (aba `Parametros`: 15 e 30 dias). Se quiser limites por fase, peça a variante: troca-se a fórmula da coluna Alerta por um `PROCV` numa tabela de SLAs.

## Pendências comuns por fase (para a mensagem de cobrança)

- 02: procuração/ata ausente; signatário sem poderes; ponto focal não indicado; DPO não indicado.
- 03: consulta a cadastros de sancionados não juntada; CNPJ divergente.
- 04: respostas da TI sobre dados, segurança, SLA e integração.
- 05: documentos faltantes; dúvida sobre natureza do instrumento; cláusula de dados.
- 06: parceiro pede alteração de mérito na minuta padrão.
- 08: assinatura eletrônica não concluída por uma das partes.
- 09: extrato não publicado no prazo.
