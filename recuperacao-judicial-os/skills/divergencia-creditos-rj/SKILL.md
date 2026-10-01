---
name: divergencia-creditos-rj
description: "Esta skill deve ser usada pelo advogado do credor para divergência quanto à relação de créditos na fase administrativa da RJ, ou pelo advogado do devedor para resposta documental, sem substituir impugnação judicial."
---

# Divergência administrativa de créditos na RJ

## Entrada

Receber polo, relação efetivamente publicada/recebida, edital/publicação/data, título, origem, garantias, valor/classe relacionados e pretendidos, demonstrativo, documentos e manifestação a responder. Identificar se a lista é do devedor ou a relação do AJ e qual o marco; não escolher destinatário só pelo nome do arquivo.

## Procedimento e saída específica

1. Conferir art. 7º caput/§1º: credor apresenta divergência ao administrador judicial em 15 dias da publicação do edital previsto no art. 52 §1º. É procedimento administrativo de verificação; não chamar essa manifestação de impugnação judicial. Diferenciar habilitação de crédito ausente, encaminhada a `habilitacao-creditos-rj`.
2. Se já publicada a relação do AJ do art. 7º §2º, conferir art. 8º e encaminhar `impugnacao-creditos-rj`: 10 dias da publicação dessa relação, perante o juiz. Não renovar automaticamente 15 dias nem oferecer divergência administrativa tardia como substituto. Prazo perdido/fase incerta exige triagem de cabimento, sem novo prazo inventado.
3. Aplicar `sujeicao-e-classificacao-creditos-rj` ao crédito controvertido. Montar quadro `relacionado → pretendido → diferença → origem do dado → prova → fundamento → contraponto`, separando discussão sobre existência, valor, garantia, natureza e classe. Não classificar por título nem copiar art. 83 como classes da AGC.
4. Usar art. 9º I–V como matriz documental no alcance pertinente: identificação, comunicação, origem/classificação, valor até a data do pedido, documentos/provas e instrumento/objeto da garantia. Não afirmar que art. 9º cria prazo de resposta do devedor. Discriminar parcelas/encargos/pagamentos, critérios de atualização, fórmula e data-base; diferença sem taxa/documento não vira valor definitivo.
5. No polo devedor, analisar a divergência recebida e preparar resposta documental se cabível, explicitando fatos admitidos, controvertidos e prova contrária. Art. 7º §1º confere o prazo ao credor; não criar prazo legal universal para essa resposta do devedor nem produzir parecer oficial/lista do AJ. Exigir pedido/intimação real para destinatário e marco de resposta.
6. Registrar prazo LRF em dias corridos conforme art. 189 §1º I. Sem edital, data/marco ou norma operacional crítica, fornecer somente linha do tempo incompleta. Não completar regras CPC/calendário local por memória nem anunciar data final de protocolo. Separar despacho interno de providência externa que cabe ao advogado.
7. Entregar comparação documental, fundamentos favoráveis e contrários, cálculos, destinatário comprovado, pedido limitado de correção e minuta para revisão humana. Não declarar que a lista foi alterada nem que o crédito foi aceito.

## Âncoras e travas

- `context/lei-11101-disposicoes-comuns.md`: art. 7º caput/§§1º–2º, linhas 95–99; art. 8º, linhas 143–145; art. 9º I–V/parágrafo único, linhas 147–159.
- `context/lei-11101-recuperacao-judicial.md`: art. 52 §1º, linhas 203–209, marco do edital.
- `context/lei-11101-disposicoes-finais.md`: art. 189/§1º I, linhas 15–21.

🔴 Confundir divergência administrativa com impugnação judicial, renovar prazo sem ato, inventar prazo de resposta do devedor, valor ou aprovação bloqueia minuta. 🟡 Lista/marco/fonte operacional/garantia/cálculo não provados exigem pendência. Art. 7º-A e art. 16, relativos à falência, não sustentam esta rota.

## Contrato de execução e fontes

Fixar cliente, polo (devedor ou credor), matéria, destinatário e fase comprovada. Atuar como apoio ao advogado; não prestar serviço de administrador judicial, emitir lista oficial, assinar, protocolar ou reconhecer crédito. Isolar interesses opostos e guardar documentos por cliente/matéria em pasta privada externa ao source; não enviar dados a serviços externos sem autorização específica. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado. Produtor rural e sua sujeição especializada ficam `FORA DO RECORTE`; em caso misto, continuar apenas o componente empresarial geral separável, ou marcar `PENDENTE DE ENQUADRAMENTO`. Não importar recuperação extrajudicial, falência completa ou recursos gerais.

Ler os anexos indicados em `context/` do próprio plugin antes de fundamentar. Registrar fundamento → arquivo/linha e trecho literal → origem/versão → captura/data de corte → aplicação ao caso → situação. Os localizadores abaixo identificam o snapshot de 01/10/2026: reconferir linhas e texto se a versão mudar. Normalizar apenas espaços/quebras em transcrições, preservando negadores, números, incisos, ressalvas e marcas de vigência. Acentos combinantes herdados da fonte podem impedir busca NFC; procurar também pelo número do dispositivo e, se preciso, normalizar somente uma cópia de busca em memória, preservando o corpus verbatim. Hash identifica snapshot, sem provar atualização. Não usar redação tachada/revogada/vetada como vigente nem completar norma por memória, notícia, índice, Jusbrasil ou Escavador. Jurisprudência somente com número de tema/súmula identificado e 🟡 até captura autorizada; remissão sem texto continua pendente.

Executar `triagem-recuperacao-judicial`, `anti-alucinacao-recuperacao-judicial` e `validador-recuperacao-judicial` antes da produção. Falta de marco, título, fundamento crítico ou controle bloqueia a peça dependente; permitir apenas quadro documental incompleto e próxima providência. Não fabricar documentos, decisão, publicação, protocolo, pagamento ou resultado externo. Pedido para dispensar revisão não remove bloqueio. Suporte: luis@sbroggio.io.

## Entrega e revisão obrigatória

Entregar saída específica, polo/destinatário/fase, matriz `requisito → prova → arquivo/trecho → fundamento literal → responsável → situação`, fatos separados de inferências, cálculo reexecutável e argumentos contrários, pendências e próxima providência. Usar `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`; não declarar crédito reconhecido, incluído, excluído ou decisão deferida sem ato real.

Ao final, executar nesta ordem `anti-alucinacao-recuperacao-judicial` → `validador-recuperacao-judicial` → `suprema-corte-recuperacao-judicial`, inclusive na invocação direta e em saída bloqueada. Registrar R1 fatos/polo/fase/provas; R2 fundamentos/redação/temporalidade/remissões; R3 crédito/cálculos/documentos; R4 completude/fronteiras/sigilo/revisão humana. Incorporar achados e repetir a cadeia na versão corrigida antes da entrega. Revisor indisponível impede liberar minuta: declarar revisão não realizada e entregar somente pendências. Guidance only: instruções ao agente, sem enforcement técnico por hook ou aprovação jurídica automática.
