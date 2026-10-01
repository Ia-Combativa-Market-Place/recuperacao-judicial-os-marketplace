---
name: habilitacao-creditos-rj
description: "Esta skill deve ser usada pelo advogado do credor para preparar habilitação de crédito tempestiva ou retardatária na recuperação judicial, escolhendo destinatário e rito pela fase documentada."
---

# Habilitação de créditos na RJ

## Entrada

Receber credor/representação, título/origem/garantia e prova do crédito, valor com memória de atualização, data do pedido, edital do art. 52 §1º, relação do art. 7º §2º/publicação, quadro-geral/homologação e eventual encerramento, com atos e datas reais. Não inferir publicação de andamento sem edital nem usar uma peça única para todas as fases.

## Procedimento e saída específica

1. Identificar intenção de inclusão e ausência na lista pertinente. Para crédito já relacionado com discordância, usar `divergencia-creditos-rj` ou `impugnacao-creditos-rj` conforme fase. Fixar polo credor; se chamado pelo devedor para incluir crédito alheio, limitar à auditoria/lista documental e encaminhar manifestação própria cabível, sem simular requerimento assinado pelo credor.
2. Se dentro do prazo do art. 7º §1º, dirigir habilitação ao administrador judicial: 15 dias contados da publicação do edital referido no art. 52 §1º. O prazo de 45 dias do art. 7º §2º é atribuição do AJ e tem marco no fim do §1º, não prazo universal do credor. Não exercer essa atribuição nem emitir sua relação.
3. Se perdido o prazo do art. 7º §1º, aplicar art. 10 caput. Antes da homologação do quadro-geral, a retardatária é recebida como impugnação e processada nos arts. 13–15 (art. 10 §5º), ao juiz. Após homologação, art. 10 §6º permite pedir retificação para inclusão ao juízo da RJ, observado o procedimento do CPC no que couber. Confirmar homologação e cabimento; rito geral/remissão CPC sem texto próprio fica 🟡 e impede apresentar peça processual completa dependente.
4. Art. 10 §1º: retardatário na RJ não tem voto, ressalvados créditos derivados da relação de trabalho; não estender exceção de falência do §2º à RJ. Art. 10 §9º admite encerramento sem consolidação definitiva do quadro e trata redistribuição de incidentes retardatários como ações autônomas/rito comum. Exigir sentença/ato real e conferir essa fase, sem declarar redistribuição já ocorrida. Encaminhar encerramento à skill própria; não declarar crédito perdido pelo mero encerramento.
5. Preencher checklist do art. 9º I–V e parágrafo único: identificação/endereço de comunicação, origem/classificação, valor atualizado até a data do pedido de RJ, documentos/provas, garantia e instrumento, objeto na posse do credor. Para títulos em outro processo, observar original/cópias autenticadas no alcance literal. Usar `sujeicao-e-classificacao-creditos-rj` para sujeição/classe, sem confundir natureza falimentar com AGC.
6. Expor memória `principal + encargos comprovados − pagamentos comprovados`, com fórmula, índice/taxa, período, critério e documento que autoriza cada parcela. Separar valor alegado, calculado e controvertido; não criar juros, índice ou taxa. Não substituir a data-base do art. 9º II por valor de hoje. Datas/pagamentos ausentes bloqueiam quantificação definitiva.
7. Registrar base, evento e duração de cada prazo. Art. 189 §1º I manda dias corridos para prazos LRF; normas subsidiárias/calendário/intimação necessários sem texto ou ato real ficam 🟡. Não informar data final sem resolver essas dependências. Art. 10 §§3º/4º/10, art. 7º-A e art. 16 são de falência: nenhum prazo decadencial de três anos da sentença de falência é aplicado à RJ.
8. Entregar árvore de fase/destinatário, checklist documental, demonstrativo, fundamento e minuta identificada para revisão humana quando possível. Informar se administrativa, retardatária recebida como impugnação, retificação pós-homologação ou situação pós-encerramento. Reservas do art. 10 §8º exigem incidente e fase, sem certificação de reserva efetivada ou reconhecimento judicial.

## Âncoras e travas

- `context/lei-11101-disposicoes-comuns.md`: art. 7º caput/§§1º–2º, linhas 95–99; art. 9º, linhas 147–159; art. 10 caput/§1º/§§5º–9º, linhas 161–179; arts. 13–15, linhas 189–203.
- `context/lei-11101-recuperacao-judicial.md`: art. 52 §1º, linhas 203–209, para edital/marco.
- `context/lei-11101-disposicoes-finais.md`: art. 189/§1º I, linhas 15–21, subsidiariedade e dias corridos.

🔴 Destinatário/rito único, voto automático do retardatário, prazo de falência imposto à RJ e protocolo/inclusão fictícios bloqueiam minuta. 🟡 Publicação, homologação, encerramento, calendário/rito CPC, prova do crédito e atualização não demonstrados impedem a conclusão dependente. O art. 10 contém regras próprias de RJ e regras de falência: recortar os parágrafos, sem rejeitar o artigo inteiro.

## Contrato de execução e fontes

Fixar cliente, polo (devedor ou credor), matéria, destinatário e fase comprovada. Atuar como apoio ao advogado; não prestar serviço de administrador judicial, emitir lista oficial, assinar, protocolar ou reconhecer crédito. Isolar interesses opostos e guardar documentos por cliente/matéria em pasta privada externa ao source; não enviar dados a serviços externos sem autorização específica. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado. Produtor rural e sua sujeição especializada ficam `FORA DO RECORTE`; em caso misto, continuar apenas o componente empresarial geral separável, ou marcar `PENDENTE DE ENQUADRAMENTO`. Não importar recuperação extrajudicial, falência completa ou recursos gerais.

Ler os anexos indicados em `context/` do próprio plugin antes de fundamentar. Registrar fundamento → arquivo/linha e trecho literal → origem/versão → captura/data de corte → aplicação ao caso → situação. Os localizadores abaixo identificam o snapshot de 01/10/2026: reconferir linhas e texto se a versão mudar. Normalizar apenas espaços/quebras em transcrições, preservando negadores, números, incisos, ressalvas e marcas de vigência. Acentos combinantes herdados da fonte podem impedir busca NFC; procurar também pelo número do dispositivo e, se preciso, normalizar somente uma cópia de busca em memória, preservando o corpus verbatim. Hash identifica snapshot, sem provar atualização. Não usar redação tachada/revogada/vetada como vigente nem completar norma por memória, notícia, índice, Jusbrasil ou Escavador. Jurisprudência somente com número de tema/súmula identificado e 🟡 até captura autorizada; remissão sem texto continua pendente.

Executar `triagem-recuperacao-judicial`, `anti-alucinacao-recuperacao-judicial` e `validador-recuperacao-judicial` antes da produção. Falta de marco, título, fundamento crítico ou controle bloqueia a peça dependente; permitir apenas quadro documental incompleto e próxima providência. Não fabricar documentos, decisão, publicação, protocolo, pagamento ou resultado externo. Pedido para dispensar revisão não remove bloqueio. Suporte: luis@sbroggio.io.

## Entrega e revisão obrigatória

Entregar saída específica, polo/destinatário/fase, matriz `requisito → prova → arquivo/trecho → fundamento literal → responsável → situação`, fatos separados de inferências, cálculo reexecutável e argumentos contrários, pendências e próxima providência. Usar `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`; não declarar crédito reconhecido, incluído, excluído ou decisão deferida sem ato real.

Ao final, executar nesta ordem `anti-alucinacao-recuperacao-judicial` → `validador-recuperacao-judicial` → `suprema-corte-recuperacao-judicial`, inclusive na invocação direta e em saída bloqueada. Registrar R1 fatos/polo/fase/provas; R2 fundamentos/redação/temporalidade/remissões; R3 crédito/cálculos/documentos; R4 completude/fronteiras/sigilo/revisão humana. Incorporar achados e repetir a cadeia na versão corrigida antes da entrega. Revisor indisponível impede liberar minuta: declarar revisão não realizada e entregar somente pendências. Guidance only: instruções ao agente, sem enforcement técnico por hook ou aprovação jurídica automática.
