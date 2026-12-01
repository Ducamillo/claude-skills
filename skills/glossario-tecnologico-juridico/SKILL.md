---
name: glossario-tecnologico-juridico
description: "Traduzir termos de tecnologia para linguagem jurídica e para cláusula de contrato/acordo, e dizer se a solução é vantajosa ou arriscada para a administração pública. Dispara em \"o que significa\" + termo técnico (API, nuvem, SLA, criptografia, token, log, backup, SaaS, open source, código-fonte, anonimização, pseudonimização, interoperabilidade, lock-in), \"explica esse termo técnico\", \"o que perguntar à TI\", \"isso é vantajoso para a administração?\", \"requisitos de segurança\", ou quando um processo trouxer jargão de TI que o jurista precise entender para redigir cláusula."
---

# Glossário tecnológico-jurídico e perguntas à área técnica

Quem lê é jurista. Para cada termo técnico que aparecer nos autos, entregue **três coisas**: (1) o que é, em uma frase simples; (2) por que importa juridicamente; (3) a cláusula ou a pergunta que daí decorre. Termos e fichas: `references/glossario.md`.

## Como usar

1. Leia os autos e extraia os termos técnicos que aparecem (ETP, TR, minuta, e-mails da área técnica).
2. Para cada um, use a ficha do glossário; se o termo não estiver lá, explique no mesmo formato e marque `[CONFIRMAR COM A TI]` onde houver dúvida técnica.
3. Monte a **lista de perguntas à área técnica** (numeradas, objetivas, que se respondam com “sim/não/valor/documento”). A conclusão jurídica que depende dessas respostas fica **condicionada** a elas.
4. Faça o **teste de vantajosidade** abaixo e registre o resultado em duas linhas.

## Teste de vantajosidade para a Administração (7 perguntas)

1. **Necessidade**: resolve um problema público real e mensurável? Qual meta?
2. **Alternativa**: existe solução já disponível (outro órgão, software livre, contrato vigente)? Por que não serve?
3. **Custo total**: preço + integração + manutenção + treinamento + saída. Há custo recorrente oculto?
4. **Dependência**: formato proprietário, API fechada, dados presos, conhecimento só com o fornecedor? Quanto custa sair?
5. **Dados**: que dados pessoais/sigilosos circulam? Quem controla? Onde ficam? Por quanto tempo?
6. **Risco operacional e reputacional**: o que acontece se falhar, vazar ou o parceiro sair? Quem responde?
7. **Isonomia e transparência**: o arranjo trata iguais de modo igual e pode ser explicado ao público e ao órgão de controle?

Resultado: `VANTAJOSO` / `VANTAJOSO COM CONDIÇÕES (listar)` / `NÃO DEMONSTRADO (faltam respostas: ...)`. Nunca declare “vantajoso” sem a resposta da área técnica às perguntas 2, 3 e 4.

## Regras

- Não afirme fato técnico que você não pode confirmar (versão de software, país do servidor, padrão de criptografia). Marque `[CONFIRMAR COM A TI]`.
- Se a técnica sugerir cláusula sem base jurídica clara (ex.: “dados em território nacional”, “código-fonte em custódia”), diga qual é o fundamento (lei, regulamento, política interna, boa prática) ou que é mera escolha de gestão.
- Não use jargão sem explicar. Preferir “nuvem (servidores de terceiros acessados pela internet)” a “IaaS/PaaS/SaaS” sem tradução.

## Saída

Duas tabelas curtas dentro da manifestação: **(a) termos técnicos e suas consequências jurídicas**; **(b) perguntas à área técnica**. Mais a conclusão do teste de vantajosidade.
