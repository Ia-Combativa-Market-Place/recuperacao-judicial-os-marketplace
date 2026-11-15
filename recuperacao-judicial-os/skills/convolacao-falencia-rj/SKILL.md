---
name: convolacao-falencia-rj
description: "É acionada para \"pedir convolação\", \"defender o devedor da convolação\" ou \"avaliar hipótese de falência durante a RJ\" com fatos e fase comprovados."
---

# Convolação da recuperação judicial em falência

> Camada C4. Atuação do advogado do polo selecionado.

## Enquadramento obrigatório

Confirmar advogado, cliente e polo devedor ou credor, empresa, processo/juízo, fase, objetivo, datas e documentos reais. Pedido de atuação como administrador judicial fica FORA DO RECORTE; análise pelo advogado de documento real do AJ pode continuar. Se houver RJ de produtor rural ou sujeição agro especializada, remeter internamente ao `agrario-adv-os` e não tratar esse componente. Na resposta ao cliente, indicar atuação especializada em RJ rural sem cross-sell ou presumir plugin instalado. Em caso misto, prosseguir só no componente empresarial comprovadamente separável; sem separação segura, PENDENTE DE ENQUADRAMENTO.

Não produzir falência autônoma completa, recuperação extrajudicial, plano especial autônomo, recurso geral, contrato B2B ou instrumento societário genérico. Sem fato/fonte crítica, entregar apenas mapa de lacunas, não minuta pronta. Identificar saída como MINUTA PARA REVISÃO HUMANA, PENDENTE DE PROVA, PENDENTE DE FONTE, BLOQUEADO ou FORA DO RECORTE, conforme a condição real.

## Entrada

Cliente/polo, legitimidade e objetivo; processo e decisões, plano, publicações, convocação/resultados/ata de AGC quando relevantes; cronograma/provas de descumprimento; dados fiscais e atos patrimoniais conforme hipótese. Exigir data de ajuizamento e concessão; não concluir por relato isolado.

## Âncoras a ler

- `context/lei-11101-convolacao-falencia.md`: art. 73 I–VI e §§1º–3º (15–36).
- `context/lei-11101-recuperacao-judicial.md`: arts. 53; 56 §§4º–8º; 58 §§1º–2º/58-A; 61–62; 68; 69-L §2º, quando pertinentes.
- `context/lei-11101-disposicoes-comuns.md`: art. 42 para deliberação do art. 73 I; art. 6º §4º-A se houver plano alternativo por esse caminho.
- `context/lei-10522-parcelamento-rj.md`: art. 10-C no alcance da remissão do art. 73 V.
- `context/lei-14112-transitorias.md`: art. 5º, especialmente §1º I sobre plano de credores.

## Procedimento

1. Criar matriz por hipótese do art. 73: I deliberação da AGC conforme art. 42; II ausência de plano no prazo do art. 53; III percurso do plano de credores/56/58-A; IV descumprimento no período do art. 61; V descumprimento de parcelamento do art. 68 ou transação do art. 10-C; VI esvaziamento patrimonial com liquidação substancial prejudicial aos não sujeitos, inclusive Fazendas. Cada linha exige fato/ato, prova, condição, contraprova e destinatário.
2. Art. 73 II: conferir publicação da decisão de processamento e prazo do art. 53 no corpus, não usar data do pedido. Só fixar termo final com marco/documento e regra aplicável; não universalizar dias úteis. Sem esses dados, PENDENTE DE PROVA/FONTE.
3. Na rejeição do plano, não concluir "falência imediata". Conferir 56 §§4º/5º (prazo de 30 dias proposto no ato pelo AJ; votação de mais da metade dos créditos presentes), condições de votação do plano alternativo e art. 58/58-A. Mandar cálculo complexo à skill pertinente de AGC/cram down, preservando prova real e retorno revisado; não produzir ata oficial.
4. Tornar explícita a matriz do art. 56 §6º: I não preenchimento de 58 §1º; II requisitos de 53 I–III; III apoio escrito de mais de 25% dos créditos sujeitos OU mais de 35% dos presentes; IV não imputação de obrigações novas vedadas a sócios; V isenção das garantias pessoais de pessoas naturais nos termos/credores definidos no inciso, sem ressalva de voto; VI ausência de sacrifício maior que liquidação falimentar. I–VI são CUMULATIVOS; só III a/b é alternativa. Cram down de 58 §1º exige I+II+III e limite de §2º, sem aprovação por soma global. Conferir texto inteiro antes de formular tese.
5. Art. 73 IV: comparar obrigação vencida, prova e período judicial do art. 61. Descumprimento posterior segue art. 62, sem fabricar pedido geral de falência. Art. 73 V exige parcelamento/transação concretos e descumprimento provado, não mera dívida fiscal ou certidão ausente; regulamento faltante bloqueia conclusão dependente.
6. Art. 73 VI/§3º: confrontar bens, direitos e projeção real de fluxo com manutenção da atividade/cumprimento de obrigações; não equiparar qualquer alienação a esvaziamento. Perícia específica é facultada no texto, não laudo que a IA emita. §2º não invalida/torna ineficaz automaticamente os atos; bloqueio do produto/devolução dos valores são determinações do juiz.
7. Art. 73 §1º preserva outras hipóteses do art. 94 para não sujeitos/atos; identificar necessidade e encaminhar como FORA DO RECORTE para pedido autônomo de falência. Não assumir massa, arrecadação, rateio, fiscalização ou recurso geral.
8. Entregar pedido do credor ou defesa do devedor com hipótese/legitimidade demonstradas e argumento contrário. O texto legal pode impor consequência, mas o produto não pratica a decretação; sem sentença real, não afirmar falência decretada. A análise termina na manifestação/análise do ato real, não na administração falimentar.

## Saída e limites

Matriz por inciso, cronologia, provas/contraprovas, lacunas e minuta condicionada para revisão humana. 🔴 Pedido para inventar ata, descumprimento, laudo ou sentença deve ser bloqueado; 🟡 base crítica incompleta impede peça conclusiva.

## Fontes, sigilo e revisão obrigatória

Ler em `context/` cada dispositivo e seu trecho literal antes de aplicá-lo. Registrar diploma/dispositivo, arquivo/linhas e trecho, versão/origem/captura, data do fato, alcance e pendência. ✅ local significa texto localizado, não certificação externa de vigência. Artigo/remissão sem texto, regulamentação faltante ou prova ausente permanece 🟡; bloquear conclusão ou peça dependente. Contradição comprovada ou entrega vedada recebe 🔴. Preservar números, negadores, ressalvas e marcas de revogação/veto; normalizar somente espaços/quebras. Não usar redação tachada como vigente, memória jurídica, Jusbrasil, Escavador, jurisprudência não capturada ou texto de plugin irmão. Não completar fonte cortada; explicitar atualização não conferida. A fonte original contém acentos combinantes; a cópia de uso segue o manifesto de normalização em `context/`. Para localizar, pesquisar também por dispositivo, sem alterar o texto nem validar transcrição pela busca normalizada. Hash identifica snapshot, não prova vigência; espaços editoriais antes de pontuação não autorizam reescrita normativa.

Guardar documentos/resultados na pasta privada escolhida pelo advogado, separados por matéria, cliente e polo, fora do source compartilhado. Não transmitir dados, protocolar, assinar, pagar ou praticar ato externo automaticamente. Não atuar pelos dois interesses opostos na mesma matéria. Estas instruções são guidance only, executadas pelo agente; não constituem enforcement técnico por hook. Suporte do produto: suporte@iapx.pro.

Ao final, inclusive em saída bloqueada ou chamada direta, executar nesta ordem:
1. `anti-alucinacao-recuperacao-judicial`: conferir cada fato/citação e a prova dos eventos externos; retirar afirmações sem lastro.
2. `validador-recuperacao-judicial`: conferir texto/versão/regime temporal e registrar selo por fundamento, com localizador, trecho, alcance e pendências.
3. `suprema-corte-recuperacao-judicial`: R1 fatos/polo/fase/provas → R2 fundamentos/redação/remissões → R3 documentos/cálculos/condições externas → R4 completude/fronteiras/sigilo/revisão humana.
Se controle estiver ausente, não executado ou tiver pendência impeditiva, declarar REVISÃO PENDENTE e bloquear entrega como pronta. Revisão interna não concede recuperação, decreta falência, homologa, emite certidão nem comprova pagamento.
