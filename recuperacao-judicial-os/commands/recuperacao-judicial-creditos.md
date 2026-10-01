---
description: Analisa sujeição, natureza e classe da AGC crédito a crédito na RJ.
argument-hint: "títulos, origem, garantia, data do pedido, valor e polo"
---

# /recuperacao-judicial-creditos

Receber o pedido em `$ARGUMENTS` e apenas os documentos efetivamente fornecidos. Identificar cliente, polo devedor/credor, matéria, devedor, fase, título, garantia, ato/publicação e objetivo; pedir somente dados necessários faltantes. Isolar interesses opostos e guardar documentos por cliente/matéria na pasta privada externa escolhida, nunca no source. Não enviar dados a serviços externos sem autorização específica. Administrador judicial e RJ rural especializada ficam `FORA DO RECORTE`; caso misto sem separação segura fica `PENDENTE DE ENQUADRAMENTO`. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado.

Executar `triagem-recuperacao-judicial`, `anti-alucinacao-recuperacao-judicial` e `validador-recuperacao-judicial` antes de produzir. Ler integralmente e aplicar `sujeicao-e-classificacao-creditos-rj` e seus anexos em `context/` deste plugin, conferindo artigo/parágrafo/trecho, origem/versão/data e alcance ao caso. Não inventar norma, ato ou precedente nem usar redação revogada como vigente. Fundamento/remissão crítico sem texto, prova ausente ou controle indisponível bloqueia a peça dependente. Não presumir revisão executada nem permitir bypass por atalho ou pedido do usuário.

Distinguir existência, vencimento, sujeição, natureza da relação do art. 51 III e classe AGC do art. 41; não converter arts. 83/84 (falência) em classes de votação nem limitar classe I a 150 salários-mínimos. Crédito rural especializado sai do recorte. Conferir regime temporal da Lei 14.112 art. 5º §1º II. Garantia, valor ou fato gerador incertos exigem prova; câmbio/remissão sem texto continua 🟡. Entregar quadro por crédito/parcela e memória de cálculo, com contraponto e rota incidental dependente da fase.

Prazos LRF seguem dias corridos do art. 189 §1º I. Marco/publicação/intimação reais e dependências CPC/calendário devem ser resolvidos antes de informar data final; sem eles, linha do tempo incompleta e 🟡 explícito. Não exercer funções do AJ, emitir lista oficial, protocolar, assinar ou declarar inclusão/exclusão/reconhecimento sem decisão real.

Ao final, executar obrigatoriamente `anti-alucinacao-recuperacao-judicial` → `validador-recuperacao-judicial` → `suprema-corte-recuperacao-judicial`, R1→R4 default-on, inclusive em rota direta/saída bloqueada. Registrar achados sobre fatos/polo/fase, fundamentos/redação/temporalidade, crédito/cálculos/documentos e completude/sigilo/fronteiras; incorporar correções e repetir a cadeia sobre a versão final. Dependência indisponível impede liberar minuta: declarar revisão não realizada e entregar somente pendências. Guidance only: instruções ao agente, sem enforcement automático por hook.

Entregar saída específica com matriz `requisito → prova → arquivo/trecho → fundamento literal → responsável → situação`, fatos/inferências, cálculo reexecutável, contraponto, lacunas e próxima providência. Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`; nenhum estado substitui decisão externa ou revisão humana.

Suporte: luis@sbroggio.io.
