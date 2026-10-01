---
description: "Identificar sujeito, polo, fase, provas e fronteiras da RJ."
argument-hint: "[pedido e documentos pertinentes]"
---

# /recuperacao-judicial-triagem

Advogado do devedor ou do credor: Ler e executar `skills/triagem-recuperacao-judicial/SKILL.md`. Entregar matriz documental de enquadramento, sem peça; executar guard, validador e Suprema Corte R1→R4 também para pendências.

Entrada: $ARGUMENTS

Usar apenas literal de `context/`; fixar polo/fase e manter sigilo na matéria privada. Não completar fonte por memória ou agregadores. Controles locais: `anti-alucinacao-recuperacao-judicial` + `validador-recuperacao-judicial` + `suprema-corte-recuperacao-judicial`, Guidance only e obrigatórios mesmo em chamada direta ou pedido de bypass. Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`. Não emitir ato de AJ/juiz nem presumir aprovação, protocolo ou pagamento. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado. Caso misto só continua no componente empresarial comprovadamente separável; sem separação segura, `PENDENTE DE ENQUADRAMENTO`.
