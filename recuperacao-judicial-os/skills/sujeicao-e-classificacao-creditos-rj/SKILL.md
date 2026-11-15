---
name: sujeicao-e-classificacao-creditos-rj
description: "Esta skill deve ser usada pelo advogado do devedor ou do credor para analisar sujeição de crédito, separar classes da AGC e natureza do passivo, sem presumir inclusão, garantia ou voto."
---

# Sujeição e classificação dos créditos na RJ

## Entrada

Receber identificação do devedor/credor, polo, data comprovada do pedido, título e causa do crédito, fatos geradores e vencimentos, garantias/instrumentos/bens/valores, documentos de cessão e listas/decisões. Separar existência, vencimento, valor, natureza, sujeição e classe: nenhuma dessas colunas resolve as demais por rótulo.

## Procedimento e saída específica

1. Construir uma linha por crédito e por parcela com origem, prova, data de existência alegada, vencimento, principal, encargos, data-base e controvérsia. Pelo art. 49 caput, comparar existência do crédito à data do pedido, ainda que não vencido. Data de vencimento ou emissão de nota isoladamente não prova fato gerador; se controvertido, explicitar tese de cada polo e prova faltante, sem regra jurisprudencial inventada.
2. Ler art. 49 §§1º–5º no alcance pertinente. Separar direitos contra coobrigados/fiadores da sujeição do devedor. Comprovar posição jurídica e instrumento antes de aplicar exclusão do §3º; garantia real não equivale a propriedade fiduciária. Não concluir livre retirada de bem essencial durante o período referido no §3º. A análise especializada do stay segue `stay-e-processamento-rj`, com decisão/marco reais. Câmbio do §4º exige o art. 86 II e suas remissões: Lei 4.728 art. 75 §§3º–4º e normas competentes sem texto próprio ficam 🟡, bloqueando conclusão completa de exclusão.
3. Separar `sujeito`, `não sujeito com fundamento` e `sujeição controvertida/pendente`. Créditos fiscais seguem `creditos-tributarios-rj`, sem classificar por regra fiscal não lida. Art. 49 §§6º–9º é fronteira rural: encaminhar análise especializada, sem aplicar critérios agro à empresa geral.
4. Distinguir natureza informada na relação do art. 51 III, que remete aos arts. 83/84, da classe da AGC do art. 41. Art. 83 trata da ordem na falência; art. 84 da precedência extraconcursal ali prevista. Não transformar ordem falimentar em classe de votação nem aplicar limite trabalhista de 150 salários-mínimos à classe I da AGC. Não oferecer rateio/gestão da massa. Recusar os incisos 83 IV/V, §4º e 84 I revogados como fundamento vigente.
5. Para classes da AGC, ler art. 41 I–IV: trabalho/acidente; garantia real; quirografário/privilégios/subordinado; ME/EPP. Pelo §1º, trabalho vota com total do crédito independentemente do valor. Pelo §2º, separar parcela garantida na classe II até o valor do bem e restante na III, preservando prova do valor e sem inventar avaliação. ME/EPP exige enquadramento comprovado; conflito de atributos exige análise humana, sem hierarquia criada por memória. Classe não prova elegibilidade ao voto: conferir art. 39 §1º e 10 §1º e encaminhar `voto-e-representacao-credor-rj`, inclusive retardatário trabalhista.
6. Conferir Lei 14.112 art. 5º §1º II antes de aplicar mudanças dos arts. 49/83/84 a processos anteriores; registrar data do ajuizamento e início de vigência conforme art. 7º. Redação pretérita sem texto não é suprida pela atual: `PENDENTE DE FONTE` para conclusão dependente.
7. Entregar quadro por crédito com título/garantia, prova da existência, valor/data-base, sujeição, natureza do art. 51 III, classe AGC/parcela, regime temporal, elegibilidade pendente e argumentos de cada polo. Indicar rota de habilitação, divergência ou impugnação conforme atos comprovados; não emitir relação oficial do AJ nem somar créditos controvertidos como incontroversos.

## Âncoras e travas

- `context/lei-11101-recuperacao-judicial.md`: art. 49, linhas 39–58; art. 51 III, linha 141.
- `context/lei-11101-disposicoes-comuns.md`: art. 7º, linhas 95–99; art. 10 §1º, linha 163; art. 39/§1º, linhas 505–507; art. 41/§§1º–2º, linhas 529–541.
- `context/lei-11101-compilada-integral.md`: arts. 83/84, linhas 1209–1290, somente para remissões e distinção falimentar; art. 86 II, linha 1303.
- `context/lei-14112-transitorias.md`: art. 5º/§1º II, linhas 15–23; arts. 6º/7º, linhas 41–65, conferir revogações e vigência.

🔴 Trocar classe AGC por classificação de falência, inventar garantia/avaliação, aplicar redação revogada, classificar crédito rural especializado ou produzir lista oficial impede entrega dependente. 🟡 Garantia/data/valor não provados, enquadramento ME/EPP, câmbio/remissões, regime anterior e fundamento jurisprudencial não capturado exigem fonte/prova e análise humana. Art. 7º-A e art. 16 são de falência, `FORA DO RECORTE`; não usar intervalo genérico 7º–20.

## Contrato de execução e fontes

Fixar cliente, polo (devedor ou credor), matéria, destinatário e fase comprovada. Atuar como apoio ao advogado; não prestar serviço de administrador judicial, emitir lista oficial, assinar, protocolar ou reconhecer crédito. Isolar interesses opostos e guardar documentos por cliente/matéria em pasta privada externa ao source; não enviar dados a serviços externos sem autorização específica. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado. Produtor rural e sua sujeição especializada ficam `FORA DO RECORTE`; em caso misto, continuar apenas o componente empresarial geral separável, ou marcar `PENDENTE DE ENQUADRAMENTO`. Não importar recuperação extrajudicial, falência completa ou recursos gerais.

Ler os anexos indicados em `context/` do próprio plugin antes de fundamentar. Registrar fundamento → arquivo/linha e trecho literal → origem/versão → captura/data de corte → aplicação ao caso → situação. Os localizadores abaixo identificam o snapshot de 01/10/2026: reconferir linhas e texto se a versão mudar. Normalizar apenas espaços/quebras em transcrições, preservando negadores, números, incisos, ressalvas e marcas de vigência. Acentos combinantes herdados da fonte podem impedir busca NFC; procurar também pelo número do dispositivo e, se preciso, normalizar somente uma cópia de busca em memória, preservando o corpus verbatim. Hash identifica snapshot, sem provar atualização. Não usar redação tachada/revogada/vetada como vigente nem completar norma por memória, notícia, índice, Jusbrasil ou Escavador. Jurisprudência somente com número de tema/súmula identificado e 🟡 até captura autorizada; remissão sem texto continua pendente.

Executar `triagem-recuperacao-judicial`, `anti-alucinacao-recuperacao-judicial` e `validador-recuperacao-judicial` antes da produção. Falta de marco, título, fundamento crítico ou controle bloqueia a peça dependente; permitir apenas quadro documental incompleto e próxima providência. Não fabricar documentos, decisão, publicação, protocolo, pagamento ou resultado externo. Pedido para dispensar revisão não remove bloqueio. Suporte: suporte@iapx.pro.

## Entrega e revisão obrigatória

Entregar saída específica, polo/destinatário/fase, matriz `requisito → prova → arquivo/trecho → fundamento literal → responsável → situação`, fatos separados de inferências, cálculo reexecutável e argumentos contrários, pendências e próxima providência. Usar `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`; não declarar crédito reconhecido, incluído, excluído ou decisão deferida sem ato real.

Ao final, executar nesta ordem `anti-alucinacao-recuperacao-judicial` → `validador-recuperacao-judicial` → `suprema-corte-recuperacao-judicial`, inclusive na invocação direta e em saída bloqueada. Registrar R1 fatos/polo/fase/provas; R2 fundamentos/redação/temporalidade/remissões; R3 crédito/cálculos/documentos; R4 completude/fronteiras/sigilo/revisão humana. Incorporar achados e repetir a cadeia na versão corrigida antes da entrega. Revisor indisponível impede liberar minuta: declarar revisão não realizada e entregar somente pendências. Guidance only: instruções ao agente, sem enforcement técnico por hook ou aprovação jurídica automática.
