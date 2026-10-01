---
name: anti-alucinacao-recuperacao-judicial
description: "Esta skill deve ser usada pelo advogado do devedor ou do credor antes e depois de entregas do recuperacao-judicial-os para rastrear fatos, citações, cálculos e eventos externos. Examina rascunho real e bloqueia invenções, inclusive /recuperacao-judicial-revisar; não certifica vigência."
---

# Guard anti-alucinação — recuperação judicial

## Conferência por afirmação

Receber rascunho real, provas e fontes. Sem material, solicitar entrada ou revisar somente a pendência recebida; não gerar rascunho para simular revisão.

1. Numerar alegações relevantes; distinguir fato documentado, declaração atribuída, norma literal, inferência identificada, proposta e pendência. Documento do cliente não prova decisão, edital, voto, aprovação, concessão ou pagamento.
2. Para fato/evento, registrar arquivo/página/trecho, emissor/data quando disponíveis, partes, objeto e alcance. Conferir decisões, publicações, listas, atas, assinaturas, procurações e comprovantes efetivos. Não inventar protocolo, certidão, laudo, balanço, extrato, pagamento ou ata oficial.
3. Para norma, localizar texto literal em `context/`; registrar artigo/parágrafo, trecho e versão. Comparar preservando negadores, números, incisos, ressalvas, revogações e tachados. Só espaços/quebras podem ser normalizados na transcrição. Busca pode usar cópia em memória NFC para localizar acentos, mas preservar o original citado; não confundir dificuldade de busca com ausência da norma.
4. Jurisprudência: sem inteiro teor oficial no corpus, número de tema/súmula identificado permanece 🟡 captura pendente; não fabricar número, tese, modulação ou precedente isolado. Link/notícia/índice e memória não comprovam teor.
5. Cálculos: origem de cada valor, data, unidade, índice/premissa e fórmula reexecutável. Para votos, distinguir presentes/elegíveis/favoráveis, classes, cabeça/valor e impedimentos. Não preencher voto ou valor ausente com zero para obter aprovação.
6. Remover alegação sem suporte ou bloquear etapa dependente. Registrar correção realmente feita versus sugerida e quais partes continuam utilizáveis. Nota de rodapé não corrige invenção essencial.

## Saída e integração

Tabela `ID → afirmação/tipo → documento ou norma/trecho → suporte → correção/bloqueio`, com versão efetiva, provas faltantes e etapas impedidas. Vigência/alcance passam a `validador-recuperacao-judicial`, depois revisão `suprema-corte-recuperacao-judicial` R1→R4 ao integrar entrega/revisar. Quando chamado pelos controles, devolver resultado ao chamador sem reiniciar a cadeia nem recursão. Não apresentar auto-revisão como revisão independente.

## Autoridade e limites

Usar exclusivamente os textos literais de `context/`, com dispositivo e trecho efetivamente lidos. Artigo sem texto, remissão não capturada, atualização não verificada ou jurisprudência sem inteiro teor: 🟡 e bloqueio do fundamento dependente. Não completar por memória, Jusbrasil, Escavador ou busca externa. Diferenciar ✅ texto conferido no alcance indicado, 🟡 fonte/prova/aplicação pendente e 🔴 contradição ou hipótese bloqueada. ✅ não certifica vigência universal nem cabimento do caso.

Fixar advogado do devedor **ou** do credor por matéria; não atuar pelos adversários simultaneamente nem compartilhar acervos. Administrador judicial, RJ do produtor rural (inclusive credor), recuperação extrajudicial, plano especial autônomo, falência completa, insolvência civil e recursos gerais ficam fora. Em caso misto, separar sujeitos/subpedidos comprovadamente; sem separação segura, suspender enquadramento e produção. Não excluir toda empresa por negociar com agro. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado.

Manter dados em pasta privada por cliente e matéria, fora do source/repositórios compartilhados. Não enviar documentos a conectores/serviços externos sem autorização específica. Regras de isolamento são operacionais; LGPD/ética sem literal no corpus não recebem número de artigo inventado. Controles são **Guidance only**, instruções ao agente, sem enforcement por hook; não presumir guard global instalado.

Estado: `PENDENTE DE PROVA`/`PENDENTE DE FONTE` se faltar suporte, `BLOQUEADO` se invenção essencial ou hipótese vedada. Nenhum selo jurídico surge pela existência da citação.
