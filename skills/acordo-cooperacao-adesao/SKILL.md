---
name: acordo-cooperacao-adesao
description: "Analisar e minutar acordo de cooperação técnica (ACT), termo de adesão, convênio sem repasse e parcerias da Administração com empresas (telecomunicações, bancos, aplicativos, plataformas) em programas como o Celular Seguro: natureza do instrumento, isonomia na adesão, plano de trabalho, compartilhamento de dados e LGPD, sigilo, propriedade intelectual, uso de marca, vigência, rescisão, publicação. Dispara em \"acordo de cooperação técnica\", \"ACT\", \"termo de adesão\", \"adesão de empresa\", \"parceria\", \"empresa parceira\", \"minuta de adesão\", \"manifestação por e-mail\", \"Celular Seguro\", \"cláusula de dados\", \"o parceiro quer alterar a minuta\"."
---

# ACT, termo de adesão e parcerias com empresas

Use junto com `analise-processo-administrativo` (método e saída) e `glossario-tecnologico-juridico`. Todo número de norma que você não puder confirmar na pasta de normativos do usuário leva `[VERIFICAR]`.

## 1. Primeira pergunta: o instrumento está certo?

| Se... | Então é provavelmente... | Regime (conferir) |
|---|---|---|
| Ninguém paga ninguém; as partes somam esforços para fim público comum | **ACT** | Lei 14.133/2021, art. 184 (aplicação subsidiária a ajustes), regulamento do órgão, modelos da AGU/consultoria jurídica [VERIFICAR] |
| A Administração transfere recursos | Convênio / termo de fomento ou colaboração | Decreto 11.531/2023 (federal) ou Lei 13.019/2014 se parceria com OSC [VERIFICAR] |
| A Administração paga, ou concede exclusividade/vantagem econômica relevante | **Contrato** (licitação ou contratação direta) | Lei 14.133/2021 — use a skill `contratacao-tecnologia-lei-14133` |
| Empresa adere a ACT-padrão já firmado/aprovado | **Termo de adesão** | O próprio ACT-padrão deve prever a adesão |

**Teste de contraprestação:** se o parceiro “doa” serviço para ganhar acesso exclusivo a dados, publicidade, vantagem competitiva ou posição de mercado, o ACT pode estar disfarçando um contrato. Descreva a vantagem e peça avaliação.

## 2. Roteiro de análise

### 2.1 Interesse público e vantajosidade
- Qual o interesse público específico (ex.: no Celular Seguro, a finalidade de proteção de usuários contra furto/roubo e uso criminoso de aparelhos)? Está escrito no plano de trabalho, com metas verificáveis?
- O que o órgão entrega (acesso a dados? exposição de marca? integração de sistemas? ofícios de bloqueio?) × o que a empresa entrega (bloqueio, cadastro, verificação, alertas, canal de atendimento)?
- Custo para o órgão (integração, sustentação, tempo da equipe) e para o parceiro; quem arca com o quê; **ausência de repasse** expressa.
- Alternativa: obrigação regulatória, norma setorial, portaria que já obrigaria o setor? Se existir, o ACT pode ser redundante ou criar tratamento desigual.

### 2.2 Isonomia e forma de adesão
- Os critérios para aderir são **objetivos, públicos e iguais** para empresas na mesma situação? Há divulgação (site, ofício-circular, chamamento) ou é convite individual?
- A minuta de adesão é a **padrão**? Se o parceiro pede alteração: (a) é mero ajuste de dados cadastrais? (b) é mudança de mérito? Se for de mérito, ou se altera o padrão para todos (aditivo ao padrão, com comunicação aos já aderentes) ou se registra a justificativa de tratamento diferenciado; nunca “abrir exceção silenciosa”.
- Adesão sem condicionantes: o termo de adesão aceita integralmente o ACT, sem reservas.

### 2.3 Quando a manifestação veio só por e-mail
- Verificar: remetente é de domínio da empresa? signatário tem poderes (contrato social, ata de eleição, procuração)? Houve confirmação por outro canal quando a manifestação for sensível?
- Juntar ao processo: e-mail íntegro (com cabeçalho e data), documentos de representação, ponto focal técnico, encarregado de dados (DPO).
- A manifestação por e-mail **instaura** o processo (interesse), mas a adesão se formaliza com termo assinado (assinatura eletrônica válida — Lei 14.063/2020 [VERIFICAR nível exigido]).

### 2.4 Cláusulas essenciais (confira cada uma na minuta)
1. **Objeto e finalidade** delimitados; vedação de uso para fim diverso.
2. **Plano de trabalho** anexo: metas, cronograma, responsáveis, indicadores, rotina de reunião.
3. **Obrigações** de cada parte, simétricas e verificáveis; ponto focal técnico e jurídico de cada lado.
4. **Ausência de repasse e de contraprestação**; cada parte custeia sua atuação.
5. **Proteção de dados (LGPD)**: quais dados, base legal, finalidade, minimização, papéis (controlador/operador/controladores conjuntos), compartilhamento com terceiros, segurança, prazo de guarda, eliminação, incidente (notificação em prazo definido), direitos dos titulares, auditoria. Atenção ao art. 26 da LGPD (uso compartilhado de dados pelo poder público e vedação de transferência a entes privados, com exceções) e ao art. 23 [VERIFICAR enquadramento].
6. **Sigilo e segurança da informação**: classificação, acesso por necessidade, registro de acessos, requisitos mínimos de segurança, tratamento de dados de investigação criminal ou sob sigilo judicial.
7. **Propriedade intelectual**: titularidade do que cada parte já tem e do que for criado em conjunto; licença de uso limitada; software e documentação.
8. **Uso de marca, nome, imagem e comunicação**: autorização prévia e específica; vedação de promoção comercial atrelada ao órgão.
9. **Ausência de vínculo** (trabalhista, societário, representação) e de exclusividade.
10. **Responsabilidade**: por danos a terceiros, por falhas da integração; limitação razoável; cláusula de integridade e anticorrupção (Lei 12.846/2013) e de conflito de interesses.
11. **Vigência, prorrogação, alteração, denúncia e rescisão**: prazo definido, aviso prévio, consequências (desconexão, eliminação de dados, transição).
12. **Solução de controvérsias**: tentativa de composição administrativa (câmara de conciliação da Administração, se existir); foro conforme o ente (federal: Justiça Federal) [VERIFICAR].
13. **Publicação do extrato** e registro; transparência ativa.
14. **Compliance setorial**: telecom (regulador setorial), financeiro (banco central), plataformas (Marco Civil) — cláusula de que o ACT não afasta obrigações legais e regulatórias.

### 2.5 Documentos do parceiro (confirmar no checklist C)
Cartão CNPJ; contrato/estatuto social e alterações; ata/procuração; documento do signatário; ponto focal e DPO; declarações (impedimentos, conflito de interesses); consulta a cadastros de sancionados; certidões **se exigidas pela norma interna** [VERIFICAR].

## 3. Matriz de riscos típica (ponto de partida)

| Risco | Mitigação |
|---|---|
| Tratamento desigual entre parceiros | Critérios objetivos publicados; minuta padrão; registro de justificativas de qualquer desvio |
| Compartilhamento excessivo de dados pessoais | Minimização; relatório de impacto; limitação de campos; cláusula de finalidade; logs |
| Vazamento ou uso indevido pelo parceiro | Requisitos de segurança; auditoria; notificação de incidente; rescisão imediata por violação |
| ACT que esconde contrato oneroso ou vantagem | Declaração de ausência de contraprestação; descrição de benefícios; parecer sobre natureza |
| Dependência operacional de um parceiro crítico | Plano de contingência; cláusula de transição; interoperabilidade |
| Uso de marca do órgão em propaganda | Autorização prévia; manual de uso; direito de retirada |
| Signatário sem poderes | Contrato social/procuração; confirmação em dois canais |
| Parceiro se retira e deixa o programa sem cobertura | Aviso prévio mínimo; ponto focal; comunicação ao público |

## 4. Saída

Aplique `analise-processo-administrativo/references/modelo-parecer.md`. Em adesões em lote, acrescente uma **tabela comparativa** (parceiro | documentos completos? | desvios da minuta padrão | risco | próximo passo) e a linha para a planilha de acompanhamento. Se o usuário pedir, redija a **minuta de cláusula** sugerida para cada ajuste, marcada como sugestão.
