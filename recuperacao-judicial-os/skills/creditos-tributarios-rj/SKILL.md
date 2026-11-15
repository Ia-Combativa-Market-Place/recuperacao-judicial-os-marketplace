---
name: creditos-tributarios-rj
description: "É acionada para \"organizar passivo fiscal\", \"analisar parcelamento na RJ\", \"conferir certidões\" ou \"avaliar transação fiscal\" com delimitação do ente e da fonte competente."
---

# Créditos tributários na recuperação judicial

> Camada C5. Atuação do advogado do polo selecionado.

## Enquadramento obrigatório

Confirmar advogado, cliente e polo devedor ou credor, empresa, processo/juízo, fase, objetivo, datas e documentos reais. Pedido de atuação como administrador judicial fica FORA DO RECORTE; análise pelo advogado de documento real do AJ pode continuar. Se houver RJ de produtor rural ou sujeição agro especializada, remeter internamente ao `agrario-adv-os` e não tratar esse componente. Na resposta ao cliente, indicar atuação especializada em RJ rural sem cross-sell ou presumir plugin instalado. Em caso misto, prosseguir só no componente empresarial comprovadamente separável; sem separação segura, PENDENTE DE ENQUADRAMENTO.

Não produzir falência autônoma completa, recuperação extrajudicial, plano especial autônomo, recurso geral, contrato B2B ou instrumento societário genérico. Sem fato/fonte crítica, entregar apenas mapa de lacunas, não minuta pronta. Identificar saída como MINUTA PARA REVISÃO HUMANA, PENDENTE DE PROVA, PENDENTE DE FONTE, BLOQUEADO ou FORA DO RECORTE, conforme a condição real.

## Entrada

Tributo/ente e responsável, fatos geradores e datas, devedor/polo, processo/fase, inscrições/lançamentos/certidões/executivos reais, valores e composição documentada, parcelamentos/transações existentes e suas condições/atos, garantias e bens constritos, proposta e objetivo. Identificar União/RFB/PGFN versus Estado/DF/Município, sem presumir competência ou modalidade pela sigla do débito.

## Âncoras a ler

- `context/lei-11101-recuperacao-judicial.md`: arts. 57 e 68 (295 e 403–405).
- `context/lei-11101-disposicoes-comuns.md`: art. 6º §7º-B (67).
- `context/ctn-recuperacao.md`: arts. 155-A/187/191-A (15–24, 35–44 e 59).
- `context/lei-10522-parcelamento-rj.md`: arts. 10-A atual (desde 43), 10-B (161) e 10-C (173), com seus parágrafos/remissões.
- `context/lei-14112-transitorias.md`: arts. 5º, especialmente §§4º/6º, e 6º I/II a para temporalidade/revogações.

## Procedimento

1. Organizar quadro por ente e crédito, com origem/fato gerador, natureza, valor/base, situação alegada versus comprovada, cobrança, garantia, fonte/ato e pendência. CTN 187: cobrança judicial tributária não se sujeita a concurso/habilitação em RJ; não jogar todo passivo fiscal em classe de AGC. Não importar regras de falência/inventário nem tese da ADPF apenas mencionada no anexo.
2. Art. 6º §7º-B: suspensões/proibições do caput não se aplicam à execução fiscal; há competência recuperacional para substituição de constrições sobre bens de capital essenciais até encerramento, por cooperação e observância das remissões. CPC 69/805 sem texto é 🟡: não inventar procedimento nem ordenar substituição. Remissão de 52 III ao antigo 6º §7º é histórica; §7º foi revogado, não constitui regra vigente de stay fiscal universal.
3. Art. 57/CTN 191-A: identificar fase e certidões/prova reais; ler ressalvas/remissões. CTN 151/205/206 não têm texto nesse recorte: declarar 🟡 e impedir conclusão completa sobre exigibilidade, suspensão ou suficiência/equivalência de certidões. Não emitir certidão, presumir quitação ou dispensar regularidade fiscal por inferência.
4. Art. 68/CTN 155-A: parcelamento depende de lei específica e condições do ente. Preservar juros/multas salvo disposição contrária, §3º de lei específica e §4º de aplicação das leis gerais do ente na ausência dela, com limite do prazo federal. Não afirmar ausência de lei sem levantamento autorizado; fonte local não capturada bloqueia modalidade/cronograma definitivos. Art. 68 parágrafo único trata do acréscimo de 20% para ME/EPP; não inferir enquadramento ou gerar plano especial autônomo.
5. União: ler só a redação atual do art. 10-A. Distinguir V (até 120 prestações) de VI (liquidação de até 30% com créditos previstos e saldo em até 84, no âmbito RFB); 84 parcelas do caput histórico tachado NÃO é modalidade atual geral. Se houver cálculo ilustrativo, usar fórmula literal, dados demonstrados, ressalvas e condições de §§1º-A/1º-B/1º-C/2º/2º-A/2º-B/4º–8º; fonte tributária/regulamentação e valores não capturados impedem simulação definitiva.
6. Art. 10-A §2º: inclusão de dívida discutida exige desistência expressa/irrevogável E renúncia às alegações, cumulativas; distinguir exclusões documentadas do §1º-C. Registrar termo/compromissos e risco de exclusão/efeitos dos §§4º/4º-A; não desistir, renunciar, liberar garantia ou aderir em nome do cliente.
7. Art. 10-B: até 24 parcelas para tributos dos incisos I/II do art. 14, cujo texto não está capturado. Marcar essa identificação 🟡, não nomear tributos por memória; preservar remissões/exclusões do §1º e acréscimo de §2º. Não usar 24 parcelas para qualquer débito.
8. Art. 10-C: proposta à PGFN para inscritos em dívida ativa da União, processamento deferido e marco do art. 57; transação alternativa, discricionária/motivada, não benefício garantido. Até 120 meses/70% são limites do texto, não concessão automática. Lei 13.988 e regulamentação são 🟡; bloquear proposta operacional/cálculo definitivo dependentes. VI prevê suspensão pelo pedido de transação com exceção de oposição justificada da PGFN apreciada pelo juízo; não confundir essa hipótese específica com suspensão de toda execução pelo simples processamento da RJ. §4º exige lei própria para aplicação por outros entes.
9. Art. 5º §§4º/6º da Lei 14.112 contém janelas transitórias ancoradas em regulamentação/entrada em vigor; não apresentar novo prazo de 60 dias em qualquer caso atual. Conferir marco/regime real. Descumprimento de acordo concretamente provado pode demandar `convolacao-falencia-rj` no alcance do art. 73 V, sem confundir dívida fiscal com falência automática.

## Saída e limites

Quadro fiscal/documental por ente, mapa de dependências e parecer condicionado para revisão humana. Pode oferecer análise federal parcial rastreável; não concluir que suspensão/certidão/transação/parcelamento está validado com remissões ausentes. Não protocolar adesão, renúncia, transação, emitir certidão, importar taxa/regulamento ou prometer resultado fiscal.

## Fontes, sigilo e revisão obrigatória

Ler em `context/` cada dispositivo e seu trecho literal antes de aplicá-lo. Registrar diploma/dispositivo, arquivo/linhas e trecho, versão/origem/captura, data do fato, alcance e pendência. ✅ local significa texto localizado, não certificação externa de vigência. Artigo/remissão sem texto, regulamentação faltante ou prova ausente permanece 🟡; bloquear conclusão ou peça dependente. Contradição comprovada ou entrega vedada recebe 🔴. Preservar números, negadores, ressalvas e marcas de revogação/veto; normalizar somente espaços/quebras. Não usar redação tachada como vigente, memória jurídica, Jusbrasil, Escavador, jurisprudência não capturada ou texto de plugin irmão. Não completar fonte cortada; explicitar atualização não conferida. A fonte original contém acentos combinantes; a cópia de uso segue o manifesto de normalização em `context/`. Para localizar, pesquisar também por dispositivo, sem alterar o texto nem validar transcrição pela busca normalizada. Hash identifica snapshot, não prova vigência; espaços editoriais antes de pontuação não autorizam reescrita normativa.

Guardar documentos/resultados na pasta privada escolhida pelo advogado, separados por matéria, cliente e polo, fora do source compartilhado. Não transmitir dados, protocolar, assinar, pagar ou praticar ato externo automaticamente. Não atuar pelos dois interesses opostos na mesma matéria. Estas instruções são guidance only, executadas pelo agente; não constituem enforcement técnico por hook. Suporte do produto: suporte@iapx.pro.

Ao final, inclusive em saída bloqueada ou chamada direta, executar nesta ordem:
1. `anti-alucinacao-recuperacao-judicial`: conferir cada fato/citação e a prova dos eventos externos; retirar afirmações sem lastro.
2. `validador-recuperacao-judicial`: conferir texto/versão/regime temporal e registrar selo por fundamento, com localizador, trecho, alcance e pendências.
3. `suprema-corte-recuperacao-judicial`: R1 fatos/polo/fase/provas → R2 fundamentos/redação/remissões → R3 documentos/cálculos/condições externas → R4 completude/fronteiras/sigilo/revisão humana.
Se controle estiver ausente, não executado ou tiver pendência impeditiva, declarar REVISÃO PENDENTE e bloquear entrega como pronta. Revisão interna não concede recuperação, decreta falência, homologa, emite certidão nem comprova pagamento.
