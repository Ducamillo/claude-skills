# Glossário tecnológico-jurídico

Formato: **Termo** — o que é · *por que importa* · **cláusula/pergunta**. Normas citadas: conferir vigência `[VERIFICAR]`.

## Dados e privacidade

- **Dado pessoal** — informação que identifica ou pode identificar uma pessoa (nome, CPF, telefone, IMEI associado a uma pessoa, localização). · *LGPD (Lei 13.709/2018) se aplica; exige finalidade, base legal, minimização.* · Pergunta: quais campos exatamente trafegam? Cláusula: lista fechada de dados e finalidade.
- **IMEI** — número de série do aparelho celular. · *Isolado, identifica o aparelho; associado a linha/usuário, pode identificar pessoa.* · Pergunta: o IMEI é tratado junto com CPF/linha? Quem vê?
- **Controlador / Operador / Encarregado (DPO)** — quem decide o tratamento / quem trata em nome do controlador / ponto de contato. · *Define responsabilidade e quem responde ao titular e à ANPD.* · Cláusula: papéis expressos; nomeação do encarregado de cada parte.
- **Compartilhamento de dados** — envio ou acesso de dados por outra entidade. · *Poder público para ente privado tem regra restritiva (LGPD, art. 26) e exige base legal clara.* · Pergunta: quem compartilha com quem, em que direção, com qual base legal?
- **Minimização** — coletar só o necessário. · Cláusula: vedação de campos além dos listados.
- **Anonimização / Pseudonimização** — tornar o dado não identificável de modo irreversível / trocar o identificador por código reversível com chave separada. · *Dado anonimizado sai da LGPD; pseudonimizado continua sob ela.* · Pergunta: reversível? quem tem a chave?
- **Relatório de impacto à proteção de dados (RIPD)** — documento que avalia riscos do tratamento. · *Pode ser exigido pela ANPD; boa prática antes de tratamento em larga escala.* · Pergunta: existe? onde está nos autos?
- **Incidente de segurança** — acesso, perda ou vazamento indevido. · *Dever de comunicar à ANPD e aos titulares (LGPD, art. 48).* · Cláusula: prazo curto de notificação entre as partes (ex.: 24 a 72h) e conteúdo mínimo.
- **Log / registro de acesso** — trilha de quem acessou o quê e quando. · *Prova, auditoria e responsabilização; Marco Civil impõe prazos de guarda a provedores.* · Cláusula: guarda, integridade, acesso pelo órgão.
- **Retenção e eliminação** — por quanto tempo guarda e como apaga. · Cláusula: prazo e certificação de eliminação ao fim do ajuste.

## Infraestrutura e contratação de TI

- **Nuvem (cloud)** — servidores de terceiros usados pela internet. Modelos: IaaS (infraestrutura), PaaS (plataforma), SaaS (software como serviço). · *Dados e sistemas ficam sob custódia do fornecedor; implica contratos, localização, auditoria e saída.* · Perguntas: onde estão os servidores (país)? quem é o provedor e os subcontratados? certificações? portabilidade? Conferir norma de segurança em nuvem aplicável `[VERIFICAR]`.
- **SaaS** — software que você usa mas não possui. · *Licença de uso, não propriedade; risco de reajuste e de descontinuação.* · Cláusula: continuidade, exportação de dados, preço e reajuste.
- **SLA / IMR (nível de serviço / medição de resultado)** — metas de disponibilidade, tempo de resposta, resolução. · *Base para glosa e sanção; sem SLA não há como cobrar desempenho.* · Cláusula: indicador, meta, método, desconto proporcional, relatório.
- **Disponibilidade (uptime)** — % do tempo em que o sistema funciona (99,9% ≈ 8h45 de queda por ano). · Pergunta: qual é a necessidade real e o custo de cada “nove”?
- **Backup / DR (recuperação de desastre)** — cópia e plano para voltar a operar. · Perguntas: frequência, local, teste de restauração, RTO (tempo para voltar) e RPO (perda máxima de dados aceitável).
- **Lock-in (aprisionamento tecnológico)** — dependência tão forte do fornecedor que trocar é inviável. · *Afeta vantajosidade e competitividade futura.* · Cláusulas: formatos abertos, exportação, documentação, transição, direito sobre dados e configurações.
- **Código-fonte / Escrow** — texto original do programa / custódia por terceiro, liberada em caso de falência ou descontinuação. · *Define se o órgão consegue manter o sistema sem o fornecedor.* · Pergunta: o órgão recebe o código? licença sobre customizações?
- **Software livre / código aberto** — licença que permite uso, estudo, modificação e redistribuição. · *Sem custo de licença, mas há custo de suporte; conferir tipo de licença (copyleft).* · Pergunta: foi considerado como alternativa no ETP?
- **Licença (perpétua, por assinatura, por usuário/dispositivo)** — · *Muda custo, renovação e risco de uso excedente (auditoria do fabricante).* · Cláusula: quantitativo, true-up, transferência.
- **Interoperabilidade** — capacidade de sistemas trocarem dados. · *Evita dependência; necessária para integração entre órgãos e parceiros.* · Pergunta: padrões abertos? documentação da integração?
- **API (interface de integração)** — porta pela qual um sistema conversa com outro. · *Define quais dados saem e entram; é onde o controle de acesso acontece.* · Perguntas: autenticação? limite de requisições? quem pode chamar? logs? versionamento? Cláusula: escopo da API, disponibilidade e responsabilidade por mau uso.
- **Autenticação / Autorização / Token / Certificado digital** — provar quem é / definir o que pode fazer / credencial temporária / identidade criptográfica (ICP-Brasil). · *Quem acessa, com qual validade jurídica e com qual rastreabilidade.* · Pergunta: método de autenticação, perfis, revogação de acessos.
- **Criptografia (em trânsito e em repouso)** — codificar dados para que só quem tem a chave leia. · *Requisito básico de segurança; quem guarda a chave controla o dado.* · Perguntas: algoritmo/versão? quem guarda as chaves? Cláusula: criptografia mínima em trânsito e em repouso.
- **Pentest / varredura de vulnerabilidades** — teste de invasão autorizado / verificação automática de falhas. · Cláusula: periodicidade, escopo, relatório, correção em prazo.
- **Multifator (MFA)** — mais de um fator para entrar. · Requisito de acesso a dados sensíveis.
- **Subcontratação / cadeia de fornecedores** — terceiros que o fornecedor usa. · *Responsabilidade e vazamento via terceiro.* · Cláusula: lista, autorização prévia, mesma exigência de segurança.
- **Sustentação / suporte / garantia** — · *Distinguir correção de defeito (garantia) de evolução (nova demanda, nova contratação).* · Pergunta: o que está incluído e por quanto tempo?
- **Fábrica de software / UST / pontos de função** — modelo de contratação de desenvolvimento por unidade de medida. · *Alto risco de má medição e de pagamento sem entrega útil.* · Pergunta: critério de aceite e medição independente?

## Termos de contratação e governança

- **ETP, TR, DFD, PCA, PDTIC** — estudo técnico preliminar, termo de referência, documento de formalização da demanda, plano de contratações anual, plano diretor de TIC. · *Peças da fase preparatória; incoerência entre elas é causa comum de nulidade/diligência.* 
- **Gestor e fiscais do contrato** — quem administra e quem acompanha técnica e administrativamente. · *Sem designação formal, não há quem ateste e quem responda.*
- **ARP (ata de registro de preços) / “carona”** — preços registrados para contratações futuras, com possibilidade de adesão por outros órgãos. · *Exige estudo de vantajosidade e atendimento integral ao objeto.*
- **ACT (acordo de cooperação técnica)** — ajuste de esforços sem repasse e sem contraprestação onerosa. · *Se há dinheiro ou vantagem econômica relevante, provavelmente é contrato.*

## Contexto de programas de segurança de celulares (se aplicável)

- **Bloqueio de aparelho/linha, lista de bloqueio, comunicação de furto/roubo** — · *Envolve dados pessoais, ordens administrativas ou judiciais, responsabilidade por bloqueio indevido e SLA de resposta ao cidadão.* · Perguntas: quem aciona o bloqueio e com que critério? há contestação/reversão? quanto tempo? quem responde por erro?
- **Integração com bancos e aplicativos** — · *Compartilhamento de sinais de fraude; limites do que o poder público pode receber/fornecer ao setor privado (LGPD).* · Perguntas: que dados vão, em que direção, por quê; há base legal e finalidade específica?
