---
name: encerramento-recuperacao-judicial
description: "É acionada para \"pedir encerramento da RJ\", \"analisar encerramento\" ou \"encerrar sem quadro-geral definitivo\" pelo advogado do devedor ou do credor."
---

# Encerramento da recuperação judicial

> Camada C4. Atuação do advogado do polo selecionado.

## Enquadramento obrigatório

Confirmar advogado, cliente e polo devedor ou credor, empresa, processo/juízo, fase, objetivo, datas e documentos reais. Pedido de atuação como administrador judicial fica FORA DO RECORTE; análise pelo advogado de documento real do AJ pode continuar. Se houver RJ de produtor rural ou sujeição agro especializada, remeter internamente ao `agrario-adv-os` e não tratar esse componente. Na resposta ao cliente, indicar atuação especializada em RJ rural sem cross-sell ou presumir plugin instalado. Em caso misto, prosseguir só no componente empresarial comprovadamente separável; sem separação segura, PENDENTE DE ENQUADRAMENTO.

Não produzir falência autônoma completa, recuperação extrajudicial, plano especial autônomo, recurso geral, contrato B2B ou instrumento societário genérico. Sem fato/fonte crítica, entregar apenas mapa de lacunas, não minuta pronta. Identificar saída como MINUTA PARA REVISÃO HUMANA, PENDENTE DE PROVA, PENDENTE DE FONTE, BLOQUEADO ou FORA DO RECORTE, conforme a condição real.

## Entrada

Decisão de concessão, plano concedido e versões posteriores, período de manutenção determinado pelo juiz, cronograma, prova das obrigações vencidas, manifestações, relatório real do AJ quando disponível, honorários/custas, incidentes de crédito e atos judiciais. Identificar pedido do devedor ou análise/resposta do credor.

## Âncoras a ler

- `context/lei-11101-recuperacao-judicial.md`: arts. 61–63, em especial 63 I–V e parágrafo único (331–352).
- `context/lei-11101-disposicoes-comuns.md`: art. 10 caput e §9º (161–181); não importar §§3º/4º/10, relativos à falência.
- `context/lei-14112-transitorias.md`: art. 5º §2º (encerramento de processos em curso).

## Procedimento

1. Conferir concessão, manutenção judicial e obrigações vencidas no período do art. 61. Não presumir que decorreram dois anos nem que todo plano está quitado; conferir carência sem deslocar a referência legal da concessão.
2. Reutilizar ou pedir demonstrativo de `cumprimento-plano-rj`, com obrigação/trecho, vencimento, prova, valor e pendência. Sem prova suficiente, não afirmar preenchimento do art. 63; entregar checklist e diligências.
3. Separar: requisitos do encerramento, determinações da sentença e providências posteriores de seus responsáveis. Art. 63 I: saldo de honorários do AJ, com quitação condicionada à prestação de contas em 30 dias e aprovação do relatório do inciso III; II: apuração do saldo de custas; III: relatório circunstanciado do AJ em no máximo 15 dias; IV: dissolução do Comitê/exoneração do AJ; V: comunicação aos órgãos indicados no texto atual. Não fazer desses atos públicos documentos emitidos pelo advogado nem inverter sua sequência presumindo tudo anterior ao pedido.
4. Aplicar expressamente art. 63 parágrafo único: encerramento não depende da consolidação do QGC. Ler art. 10 §9º sobre incidentes retardatários e redistribuição como ações autônomas ao juízo da recuperação, sob rito comum. QGC pendente não é veto universal nem extinção presumida dos incidentes. Não preencher procedimento do CPC sem texto capturado.
5. Para processo em curso, conferir art. 5º §2º da Lei 14.112 e a faculdade do juiz dentro do período do art. 61; não apresentar encerramento antecipado como automático. Distinguir a interpretação condicionada da decisão já documentada.
6. Descrever obrigações futuras/saldo ainda existente e art. 62 para descumprimento posterior. Não confundir encerramento com quitação total, extinção de todo crédito, liberação automática de garantia ou baixa cadastral já realizada. No polo credor, indicar objeções provadas, sem opor só a ausência de QGC definitivo.
7. Elaborar pedido/parecer com prova por condição e pedidos ao juízo. Sem sentença real, usar "encerramento requerido/analisado", nunca "RJ encerrada". Se houver sentença, analisar só o seu teor documentado e providências efetivamente comprovadas.

## Saída e limites

Entregar checklist `condição → prova → fundamento → situação`, manifestação do polo selecionado e mapa de obrigações futuras/incidentes/providências. Minuta identificada para revisão humana. Não lavrar sentença, exonerar AJ, dissolver Comitê, ordenar comunicações, emitir quitação ou simular baixa/encerramento externo.

## Fontes, sigilo e revisão obrigatória

Ler em `context/` cada dispositivo e seu trecho literal antes de aplicá-lo. Registrar diploma/dispositivo, arquivo/linhas e trecho, versão/origem/captura, data do fato, alcance e pendência. ✅ local significa texto localizado, não certificação externa de vigência. Artigo/remissão sem texto, regulamentação faltante ou prova ausente permanece 🟡; bloquear conclusão ou peça dependente. Contradição comprovada ou entrega vedada recebe 🔴. Preservar números, negadores, ressalvas e marcas de revogação/veto; normalizar somente espaços/quebras. Não usar redação tachada como vigente, memória jurídica, Jusbrasil, Escavador, jurisprudência não capturada ou texto de plugin irmão. Não completar fonte cortada; explicitar atualização não conferida. A fonte original contém acentos combinantes; a cópia de uso segue o manifesto de normalização em `context/`. Para localizar, pesquisar também por dispositivo, sem alterar o texto nem validar transcrição pela busca normalizada. Hash identifica snapshot, não prova vigência; espaços editoriais antes de pontuação não autorizam reescrita normativa.

Guardar documentos/resultados na pasta privada escolhida pelo advogado, separados por matéria, cliente e polo, fora do source compartilhado. Não transmitir dados, protocolar, assinar, pagar ou praticar ato externo automaticamente. Não atuar pelos dois interesses opostos na mesma matéria. Estas instruções são guidance only, executadas pelo agente; não constituem enforcement técnico por hook. Suporte do produto: suporte@iapx.pro.

Ao final, inclusive em saída bloqueada ou chamada direta, executar nesta ordem:
1. `anti-alucinacao-recuperacao-judicial`: conferir cada fato/citação e a prova dos eventos externos; retirar afirmações sem lastro.
2. `validador-recuperacao-judicial`: conferir texto/versão/regime temporal e registrar selo por fundamento, com localizador, trecho, alcance e pendências.
3. `suprema-corte-recuperacao-judicial`: R1 fatos/polo/fase/provas → R2 fundamentos/redação/remissões → R3 documentos/cálculos/condições externas → R4 completude/fronteiras/sigilo/revisão humana.
Se controle estiver ausente, não executado ou tiver pendência impeditiva, declarar REVISÃO PENDENTE e bloquear entrega como pronta. Revisão interna não concede recuperação, decreta falência, homologa, emite certidão nem comprova pagamento.
