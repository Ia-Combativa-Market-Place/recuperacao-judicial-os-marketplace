---
name: dip-financiamento-rj
description: "É acionada para \"analisar financiamento DIP\", \"pedir autorização de financiamento\" ou \"conferir prioridade e garantias do financiador\" no âmbito concursal."
---

# Financiamento DIP na recuperação judicial

> Camada C5. Atuação do advogado do polo selecionado.

## Enquadramento obrigatório

Confirmar advogado, cliente e polo devedor ou credor, empresa, processo/juízo, fase, objetivo, datas e documentos reais. Pedido de atuação como administrador judicial fica FORA DO RECORTE; análise pelo advogado de documento real do AJ pode continuar. Se houver RJ de produtor rural ou sujeição agro especializada, remeter internamente ao `agrario-adv-os` e não tratar esse componente. Na resposta ao cliente, indicar atuação especializada em RJ rural sem cross-sell ou presumir plugin instalado. Em caso misto, prosseguir só no componente empresarial comprovadamente separável; sem separação segura, PENDENTE DE ENQUADRAMENTO.

Não produzir falência autônoma completa, recuperação extrajudicial, plano especial autônomo, recurso geral, contrato B2B ou instrumento societário genérico. Sem fato/fonte crítica, entregar apenas mapa de lacunas, não minuta pronta. Identificar saída como MINUTA PARA REVISÃO HUMANA, PENDENTE DE PROVA, PENDENTE DE FONTE, BLOQUEADO ou FORA DO RECORTE, conforme a condição real.

## Entrada

Devedor/financiador e polo representado; processo/decisões; necessidade e destinação demonstradas; proposta/instrumento real, valores comprometidos e efetivamente desembolsados, datas, boa-fé/documentos, bens do ativo não circulante, titularidade, gravames originais, garantias pretendidas, avaliação técnica real e Comitê se existente.

## Âncoras a ler

- `context/lei-11101-recuperacao-judicial.md`: arts. 66–67 e 69-A–69-F (383–401 e 417–433).
- `context/lei-11101-compilada-integral.md`: art. 84 caput e I-A/I-B/I-C/I-E (1265–1290), apenas para repercussão concursal do DIP.
- `context/lei-14112-transitorias.md`: art. 5º §1º II, quanto a alterações da classificação do art. 84.

## Procedimento

1. Conferir fase, necessidade/destinação e fonte dos recursos. Art. 69-A: durante RJ, juiz poderá autorizar financiamento nos termos de 66/67, depois de ouvido Comitê se houver, com bens/direitos próprios ou de terceiros do ativo não circulante para atividades/despesas de reestruturação/preservação do valor. Proposta não é autorização; decisão não comprova desembolso.
2. Examinar titularidade/ônus e decisão/plano pertinentes à oneração conforme art. 66. Não presumir bens livres, consentimento de terceiro, valor de avaliação ou autorização. Lei/ato societário/regime técnico não capturado é 🟡, sem completar formalidades por memória.
3. Art. 69-B: proteção diante da modificação recursal da autorização exige financiador de boa-fé e desembolso já efetivado. Demonstrar prova/data/quantia de cada liberação; não estender a compromisso de recursos futuros nem prometer intangibilidade absoluta de todo contrato.
4. Art. 69-C: garantia subordinada pode ser autorizada sem anuência do detentor da original, mas fica limitada ao eventual excesso resultante da alienação do ativo. §2º exclui qualquer modalidade de alienação ou cessão fiduciária desse mecanismo. Garantia original fiduciária impede usar o caput como dispensa geral de anuência; não aplicar a exceção só à garantia nova. Sem dados de ônus/valor, não calcular sobra garantida.
5. Art. 69-D: convolação antes da liberação integral rescinde automaticamente o contrato; garantias/preferências são conservadas só até valores efetivamente entregues antes da sentença. Separar limite contratado, saldo não liberado e valor protegido, sem gerar ou presumir sentença.
6. Arts. 69-E/F permitem financiador/garantidor inclusive credor, familiar, sócio/integrante de grupo e terceiro, conforme texto. Identificar vínculos e titularidade reais; esse rol não sana sozinho conflito, poder de disposição, ônus ou documentação faltante.
7. Art. 84 I-B: prioridade extraconcursal do valor efetivamente entregue em conformidade com a Seção IV-A; distinguir I-B de I-E/67 e preservar precedências da ordem, inclusive I-A. Não anunciar "prioridade absoluta sobre todos", nem usar inciso I revogado. Verificar regime temporal do art. 5º §1º II; classificação falimentar serve ao efeito analisado, não a execução de rateio pelo produto.
8. Para advogado do devedor, elaborar requerimento concursal com condições/anexos; para credor/financiador, parecer e eventual manifestação sobre proteção, limites e riscos. Não gerar contrato B2B genérico ou laudo técnico nem garantir obtenção judicial de crédito/garantia.

## Saída e limites

Quadro `recurso comprometido/desembolsado → data/prova → destinação → bem/ônus → autorização → fundamento → proteção/limite → pendência`, checklist e minuta concursal para revisão humana. A ausência de desembolso real, autorização ou dado crítico deve permanecer visível; não preencher extrato, assinatura, contrato executado ou garantia fictícios.

## Fontes, sigilo e revisão obrigatória

Ler em `context/` cada dispositivo e seu trecho literal antes de aplicá-lo. Registrar diploma/dispositivo, arquivo/linhas e trecho, versão/origem/captura, data do fato, alcance e pendência. ✅ local significa texto localizado, não certificação externa de vigência. Artigo/remissão sem texto, regulamentação faltante ou prova ausente permanece 🟡; bloquear conclusão ou peça dependente. Contradição comprovada ou entrega vedada recebe 🔴. Preservar números, negadores, ressalvas e marcas de revogação/veto; normalizar somente espaços/quebras. Não usar redação tachada como vigente, memória jurídica, Jusbrasil, Escavador, jurisprudência não capturada ou texto de plugin irmão. Não completar fonte cortada; explicitar atualização não conferida. A fonte original contém acentos combinantes; a cópia de uso segue o manifesto de normalização em `context/`. Para localizar, pesquisar também por dispositivo, sem alterar o texto nem validar transcrição pela busca normalizada. Hash identifica snapshot, não prova vigência; espaços editoriais antes de pontuação não autorizam reescrita normativa.

Guardar documentos/resultados na pasta privada escolhida pelo advogado, separados por matéria, cliente e polo, fora do source compartilhado. Não transmitir dados, protocolar, assinar, pagar ou praticar ato externo automaticamente. Não atuar pelos dois interesses opostos na mesma matéria. Estas instruções são guidance only, executadas pelo agente; não constituem enforcement técnico por hook. Suporte do produto: luis@sbroggio.io.

Ao final, inclusive em saída bloqueada ou chamada direta, executar nesta ordem:
1. `anti-alucinacao-recuperacao-judicial`: conferir cada fato/citação e a prova dos eventos externos; retirar afirmações sem lastro.
2. `validador-recuperacao-judicial`: conferir texto/versão/regime temporal e registrar selo por fundamento, com localizador, trecho, alcance e pendências.
3. `suprema-corte-recuperacao-judicial`: R1 fatos/polo/fase/provas → R2 fundamentos/redação/remissões → R3 documentos/cálculos/condições externas → R4 completude/fronteiras/sigilo/revisão humana.
Se controle estiver ausente, não executado ou tiver pendência impeditiva, declarar REVISÃO PENDENTE e bloquear entrega como pronta. Revisão interna não concede recuperação, decreta falência, homologa, emite certidão nem comprova pagamento.
