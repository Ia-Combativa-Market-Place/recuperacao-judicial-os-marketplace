---
name: cumprimento-plano-rj
description: "É acionada para \"acompanhar o cumprimento do plano\", \"conferir pagamentos\" ou \"responder a alegação de inadimplemento\" pelo advogado do devedor ou do credor."
---

# Cumprimento do plano de recuperação judicial

> Camada C4. Atuação do advogado do polo selecionado.

## Enquadramento obrigatório

Confirmar advogado, cliente e polo devedor ou credor, empresa, processo/juízo, fase, objetivo, datas e documentos reais. Pedido de atuação como administrador judicial fica FORA DO RECORTE; análise pelo advogado de documento real do AJ pode continuar. Se houver RJ de produtor rural ou sujeição agro especializada, remeter internamente ao `agrario-adv-os` e não tratar esse componente. Na resposta ao cliente, indicar atuação especializada em RJ rural sem cross-sell ou presumir plugin instalado. Em caso misto, prosseguir só no componente empresarial comprovadamente separável; sem separação segura, PENDENTE DE ENQUADRAMENTO.

Não produzir falência autônoma completa, recuperação extrajudicial, plano especial autônomo, recurso geral, contrato B2B ou instrumento societário genérico. Sem fato/fonte crítica, entregar apenas mapa de lacunas, não minuta pronta. Identificar saída como MINUTA PARA REVISÃO HUMANA, PENDENTE DE PROVA, PENDENTE DE FONTE, BLOQUEADO ou FORA DO RECORTE, conforme a condição real.

## Entrada

Plano e versões efetivamente concedidas; decisão de concessão e decisões posteriores; cronograma por obrigação/credor, condições, vencimentos, carência e critérios de atualização; extratos/recibos/documentos reais; manifestações e publicações pertinentes. Alegação do cliente não comprova pagamento nem inadimplemento.

## Âncoras a ler

- `context/lei-11101-recuperacao-judicial.md`: arts. 59 e 61–63 (linhas 315–322 e 331–352 no snapshot de captura).
- `context/lei-11101-convolacao-falencia.md`: art. 73 IV, no alcance da remissão do art. 61 §1º.
- `context/lei-14112-transitorias.md`: art. 5º, especialmente §2º.
- `context/lei-11101-disposicoes-finais.md`: art. 189 §1º I para prazos legais; não substituir vencimentos contratuais por essa regra.

## Procedimento

1. Fixar o plano concedido e os atos posteriores comprovados. Distinguir pedido, processamento, concessão, revisão do plano e mero rascunho. Conferir sujeito e obrigação abrangidos sem reclassificar todo passivo por nome do título.
2. Montar linha do tempo da concessão e do período de manutenção efetivamente determinado pelo juiz. Art. 61 permite determinação judicial até o cumprimento das obrigações que vencerem até, no máximo, dois anos depois da concessão, independentemente da carência. Não reiniciar o prazo pela carência nem presumir supervisão obrigatória e uniforme de dois anos.
3. Para cada obrigação, apresentar previsto × comprovado × pendente: credor, cláusula/versão, fórmula, principal/base, atualização permitida, vencimento, condição, recibo/trecho, valor efetivo, divergência e saldo. Não inventar índice/taxa, arredondamento, pagamento ou regra técnica contábil. Dados insuficientes impedem saldo definitivo.
4. Identificar obrigação vencida no período do art. 61 e eventual descumprimento com prova. Examinar art. 61 §1º e art. 73 IV; chamar `convolacao-falencia-rj` apenas quando a hipótese for pertinente, distinguindo análise/requerimento do ato judicial. Art. 61 §2º trata de direitos/garantias após falência decretada, deduzidos valores pagos; não restaurar garantias pela mera alegação.
5. Após o período do art. 61, separar art. 62: o credor pode requerer execução específica ou falência com base no art. 94. Registrar encaminhamento, sem expandir a skill em execução geral ou pedido autônomo de falência. Não aplicar art. 73 IV indistintamente a toda obrigação posterior.
6. Se todas as obrigações pertinentes estiverem demonstradas e o objetivo for encerramento, chamar `encerramento-recuperacao-judicial`. Não considerar fim da supervisão como quitação das parcelas futuras. Não substituir relatório oficial do AJ por quadro do advogado.

## Saída e limites

Entregar demonstrativo rastreável, linha do tempo, lacunas e manifestação do polo selecionado, se houver lastro, como MINUTA PARA REVISÃO HUMANA. Identificar o destinatário e os pedidos concretos. Não emitir certificação de cumprimento, relatório mensal oficial, sentença, baixa, recibo ou protocolo; ausência de prova gera PENDENTE DE PROVA.

## Fontes, sigilo e revisão obrigatória

Ler em `context/` cada dispositivo e seu trecho literal antes de aplicá-lo. Registrar diploma/dispositivo, arquivo/linhas e trecho, versão/origem/captura, data do fato, alcance e pendência. ✅ local significa texto localizado, não certificação externa de vigência. Artigo/remissão sem texto, regulamentação faltante ou prova ausente permanece 🟡; bloquear conclusão ou peça dependente. Contradição comprovada ou entrega vedada recebe 🔴. Preservar números, negadores, ressalvas e marcas de revogação/veto; normalizar somente espaços/quebras. Não usar redação tachada como vigente, memória jurídica, Jusbrasil, Escavador, jurisprudência não capturada ou texto de plugin irmão. Não completar fonte cortada; explicitar atualização não conferida. A fonte original contém acentos combinantes; a cópia de uso segue o manifesto de normalização em `context/`. Para localizar, pesquisar também por dispositivo, sem alterar o texto nem validar transcrição pela busca normalizada. Hash identifica snapshot, não prova vigência; espaços editoriais antes de pontuação não autorizam reescrita normativa.

Guardar documentos/resultados na pasta privada escolhida pelo advogado, separados por matéria, cliente e polo, fora do source compartilhado. Não transmitir dados, protocolar, assinar, pagar ou praticar ato externo automaticamente. Não atuar pelos dois interesses opostos na mesma matéria. Estas instruções são guidance only, executadas pelo agente; não constituem enforcement técnico por hook. Suporte do produto: luis@sbroggio.io.

Ao final, inclusive em saída bloqueada ou chamada direta, executar nesta ordem:
1. `anti-alucinacao-recuperacao-judicial`: conferir cada fato/citação e a prova dos eventos externos; retirar afirmações sem lastro.
2. `validador-recuperacao-judicial`: conferir texto/versão/regime temporal e registrar selo por fundamento, com localizador, trecho, alcance e pendências.
3. `suprema-corte-recuperacao-judicial`: R1 fatos/polo/fase/provas → R2 fundamentos/redação/remissões → R3 documentos/cálculos/condições externas → R4 completude/fronteiras/sigilo/revisão humana.
Se controle estiver ausente, não executado ou tiver pendência impeditiva, declarar REVISÃO PENDENTE e bloquear entrega como pronta. Revisão interna não concede recuperação, decreta falência, homologa, emite certidão nem comprova pagamento.
