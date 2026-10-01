---
name: impugnacao-creditos-rj
description: "Esta skill deve ser usada pelo advogado do credor ou do devedor para impugnar crédito ou preparar resposta na RJ, fixando legitimidade, relação publicada, fase judicial e provas, sem confundir objeção ao plano."
---

# Impugnação judicial de créditos na RJ

## Entrada

Receber polo/cliente, relação do AJ e sua publicação, decisão/homologação se existente, petição/intimação a responder, legitimidade, crédito, fundamentos, provas, demonstrativo, garantias e pedido. Identificar se impugnante, credor cujo crédito foi impugnado ou devedor intimado; não usar uma resposta indiferenciada.

## Procedimento e saída específica

1. Ler art. 8º: prazo de 10 dias da publicação da relação do art. 7º §2º; legitimados ali são Comitê, qualquer credor, devedor/seus sócios ou MP. Produzir somente para advogado do credor/devedor dentro do produto; presença dos demais legitimados não autoriza atuar como AJ, Comitê ou MP. Objeto: ausência, legitimidade, importância ou classificação do crédito. Exigir prova do marco/legitimidade e não substituir divergência administrativa do art. 7º §1º.
2. Pelo art. 13, dirigir petição ao juiz, juntar documentos e indicar provas necessárias; autuação apartada, com uma só autuação para impugnações do mesmo crédito. Confrontar crédito/lista/documentos e chamar `sujeicao-e-classificacao-creditos-rj`; separar existência, sujeição, valor e classe. Art. 15 descreve providências do juiz, que não são ato da skill nem decisão presumida.
3. Na resposta do credor cujo crédito foi impugnado, art. 11 prevê intimação para contestar em 5 dias com documentos/provas. Na manifestação do devedor, art. 12 prevê sua intimação após o prazo do art. 11, em prazo comum de 5 dias com Comitê, se houver. Confirmar cada intimação e fase; não contar ambos da mesma publicação da lista. Parecer do AJ no art. 12 parágrafo único é atribuição externa e fica fora da entrega.
4. Distinguir retardatária pré-homologação (art. 10 §5º, arts. 13–15), inclusão pós-homologação (art. 10 §6º) e incidentes pós-encerramento (art. 10 §9º), encaminhando `habilitacao-creditos-rj` se pedido de inclusão. O §1º tem efeito de voto específico da RJ com exceção trabalhista; §§3º/4º/10 são regras de falência. Art. 7º-A e art. 16 também são de falência, `FORA DO RECORTE`.
5. Art. 18: consolidação pelo AJ e homologação pelo juiz, sem emitir QGC oficial. Se pretendida revisão de crédito por falsidade/dolo/simulação/fraude/erro essencial/documentos ignorados, conferir separadamente art. 19: legitimados, hipótese/prova e limite até encerramento, juízo do §1º e caução do §2º. Não chamar toda discordância tardia de art. 19. Devedor não está no rol literal de autores do caput: não inventar legitimidade; pode preparar defesa no polo devedor conforme ato recebido. Rito CPC remetido sem captura própria é 🟡 e bloqueia peça completa dependente.
6. Para decisão já proferida, ler art. 17 apenas para identificar encaminhamento: agravo e efeitos possíveis do parágrafo único não surgem automaticamente. Recursos gerais são fora do recorte; não produzir recurso nem prazo recursal inventado. Art. 20 é hipótese específica do credor particular de sócio ilimitadamente responsável, sem extensão universal a qualquer sócio; sem enquadramento/prova, não usar.
7. Registrar cada prazo LRF em dias corridos (art. 189 §1º I), evento/ato, duração e dependências operacionais; não calcular data final sem resolver marco, intimação e fonte necessária. Quantificar diferença por fórmula/documentos/data-base e art. 9º II no que pertinente, sem criar taxa/índice. Pedido de reserva deve indicar art. 10 §8º, incidente e fase, sem anunciar reserva constituída.
8. Entregar quadro `alegação → fato/prova → contraponto → fundamento literal → valor/classe questionados → pedido`, minuta própria de impugnação, contestação do credor ou manifestação do devedor, índice de anexos e provas requeridas. Não confundir com objeção ao plano (`objecao-plano-rj`) nem emitir inclusão/exclusão judicial fictícia.

## Âncoras e travas

- `context/lei-11101-disposicoes-comuns.md`: art. 8º, linhas 143–145; art. 9º, linhas 147–159; art. 10 caput/§1º/§§5º–9º, linhas 161–179; arts. 11–15, linhas 183–203; arts. 17–20, linhas 211–225, no alcance específico descrito.
- `context/lei-11101-disposicoes-finais.md`: art. 189/§1º I, linhas 15–21.

🔴 Prazo/marco universal, confusão com objeção ao plano, legitimidade fabricada do art. 19, regra de falência aplicada à RJ e decisão/protocolo fictícios bloqueiam peça. 🟡 Intimação/publicação, prova do crédito/hipótese do art. 19, cálculo e rito subsidiário sem captura impedem conclusão dependente. Não usar intervalo indiferenciado 8º–20.

## Contrato de execução e fontes

Fixar cliente, polo (devedor ou credor), matéria, destinatário e fase comprovada. Atuar como apoio ao advogado; não prestar serviço de administrador judicial, emitir lista oficial, assinar, protocolar ou reconhecer crédito. Isolar interesses opostos e guardar documentos por cliente/matéria em pasta privada externa ao source; não enviar dados a serviços externos sem autorização específica. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado. Produtor rural e sua sujeição especializada ficam `FORA DO RECORTE`; em caso misto, continuar apenas o componente empresarial geral separável, ou marcar `PENDENTE DE ENQUADRAMENTO`. Não importar recuperação extrajudicial, falência completa ou recursos gerais.

Ler os anexos indicados em `context/` do próprio plugin antes de fundamentar. Registrar fundamento → arquivo/linha e trecho literal → origem/versão → captura/data de corte → aplicação ao caso → situação. Os localizadores abaixo identificam o snapshot de 01/10/2026: reconferir linhas e texto se a versão mudar. Normalizar apenas espaços/quebras em transcrições, preservando negadores, números, incisos, ressalvas e marcas de vigência. Acentos combinantes herdados da fonte podem impedir busca NFC; procurar também pelo número do dispositivo e, se preciso, normalizar somente uma cópia de busca em memória, preservando o corpus verbatim. Hash identifica snapshot, sem provar atualização. Não usar redação tachada/revogada/vetada como vigente nem completar norma por memória, notícia, índice, Jusbrasil ou Escavador. Jurisprudência somente com número de tema/súmula identificado e 🟡 até captura autorizada; remissão sem texto continua pendente.

Executar `triagem-recuperacao-judicial`, `anti-alucinacao-recuperacao-judicial` e `validador-recuperacao-judicial` antes da produção. Falta de marco, título, fundamento crítico ou controle bloqueia a peça dependente; permitir apenas quadro documental incompleto e próxima providência. Não fabricar documentos, decisão, publicação, protocolo, pagamento ou resultado externo. Pedido para dispensar revisão não remove bloqueio. Suporte: luis@sbroggio.io.

## Entrega e revisão obrigatória

Entregar saída específica, polo/destinatário/fase, matriz `requisito → prova → arquivo/trecho → fundamento literal → responsável → situação`, fatos separados de inferências, cálculo reexecutável e argumentos contrários, pendências e próxima providência. Usar `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`; não declarar crédito reconhecido, incluído, excluído ou decisão deferida sem ato real.

Ao final, executar nesta ordem `anti-alucinacao-recuperacao-judicial` → `validador-recuperacao-judicial` → `suprema-corte-recuperacao-judicial`, inclusive na invocação direta e em saída bloqueada. Registrar R1 fatos/polo/fase/provas; R2 fundamentos/redação/temporalidade/remissões; R3 crédito/cálculos/documentos; R4 completude/fronteiras/sigilo/revisão humana. Incorporar achados e repetir a cadeia na versão corrigida antes da entrega. Revisor indisponível impede liberar minuta: declarar revisão não realizada e entregar somente pendências. Guidance only: instruções ao agente, sem enforcement técnico por hook ou aprovação jurídica automática.
