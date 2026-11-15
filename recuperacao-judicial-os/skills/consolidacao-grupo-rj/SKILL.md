---
name: consolidacao-grupo-rj
description: "É acionada para \"pedir consolidação de grupo\", \"distinguir consolidação processual e substancial\" ou \"defender separação de ativos e passivos\" na recuperação judicial."
---

# Consolidação processual e substancial do grupo

> Camada C5. Atuação do advogado do polo selecionado.

## Enquadramento obrigatório

Confirmar advogado, cliente e polo devedor ou credor, empresa, processo/juízo, fase, objetivo, datas e documentos reais. Pedido de atuação como administrador judicial fica FORA DO RECORTE; análise pelo advogado de documento real do AJ pode continuar. Se houver RJ de produtor rural ou sujeição agro especializada, remeter internamente ao `agrario-adv-os` e não tratar esse componente. Na resposta ao cliente, indicar atuação especializada em RJ rural sem cross-sell ou presumir plugin instalado. Em caso misto, prosseguir só no componente empresarial comprovadamente separável; sem separação segura, PENDENTE DE ENQUADRAMENTO.

Não produzir falência autônoma completa, recuperação extrajudicial, plano especial autônomo, recurso geral, contrato B2B ou instrumento societário genérico. Sem fato/fonte crítica, entregar apenas mapa de lacunas, não minuta pronta. Identificar saída como MINUTA PARA REVISÃO HUMANA, PENDENTE DE PROVA, PENDENTE DE FONTE, BLOQUEADO ou FORA DO RECORTE, conforme a condição real.

## Entrada

Empresas/devedores identificados separadamente, controle societário comprovado, documentação individual, principal estabelecimento, processos/decisões, ativos/passivos e titulares, vínculos/garantias/créditos intragrupo, evidências da confusão, estimativa fundamentada de custo/tempo de identificação e plano/atas reais. Selecionar devedor ou credor e os sujeitos representados.

## Âncoras a ler

- `context/lei-11101-recuperacao-judicial.md`: arts. 69-G–69-L (441–484), 51 para documentação individual e requisitos empresariais pertinentes.
- `context/lei-11101-disposicoes-comuns.md`: art. 3º na remissão do art. 69-G §2º.
- `context/lei-11101-recuperacao-judicial.md`: arts. 56/58 no alcance da deliberação/homologação; chamar skill de AGC/cram down para o exame correspondente.

## Procedimento

1. Mapear entidades sem deduzir controle comum pelo nome/família/endereço. Art. 69-G exige devedores que atendam aos requisitos legais e integrem grupo sob controle societário comum; cada devedor instrui individualmente conforme art. 51. Conferir competência pelo principal estabelecimento entre os devedores, nos termos de 69-G §2º/3º. Falta de prova impede afirmar enquadramento.
2. Art. 69-H: documentação adequada conduz à nomeação de um AJ pelo juízo; não oferecer esse serviço nem assumir designação. Examinar documentos só sob a atuação do advogado.
3. Consolidação processual (69-I): coordenar atos preservando independência de devedores/ativos/passivos. Meios independentes/específicos podem constar em plano único; isso não cria passivo comum. Deliberações/AGCs, quóruns e atas são por devedor. Construir bases separadas e chamar `agc-e-quoruns-rj` quando necessário; não fabricar atas oficiais.
4. Preservar 69-I §§4º/5º: alguns podem obter concessão e outros falência, com desmembramento. Não declarar mesmo destino universal nem falência por simples consolidação processual.
5. Consolidação substancial (69-J) é excepcional e depende de autorização judicial: devedores do mesmo grupo econômico em RJ sob consolidação processual; constatação de interconexão E confusão de ativos ou passivos, de modo que titularidade não seja identificável sem excessivo dispêndio de tempo/recursos; CUMULATIVAMENTE, no mínimo DUAS de I garantias cruzadas, II controle/dependência, III identidade total/parcial societária, IV atuação conjunta no mercado. Registrar prova distinta para premissa e cada hipótese, contagem e contraprova. Duas hipóteses sem a premissa de confusão não bastam; confusão com só uma tampouco. Não converter "poderá" em concessão obrigatória.
6. Art. 69-K: apenas admitida substancial, ativos/passivos são tratados como devedor único; §1º extingue garantias fidejussórias e créditos intragrupo no seu alcance. §2º preserva garantia real, salvo aprovação expressa do titular. Não estender efeito da fidejussória a garantia real, nem usar cadastro do grupo como decisão de unificação.
7. Art. 69-L: plano unitário/AGC dos credores dos devedores após admissão; manter deliberação/homologação e analisar §2º (rejeição do unitário/convolação dos devedores sob substancial) com ato, resultado e contexto reais. Não fabricar aprovação/rejeição/sentença nem operar falência completa.
8. Propor pedido do devedor ou parecer/manifestações do credor, com argumentos favoráveis e contrários e efeitos por garantia/entidade. Instrumentos societários gerais, criação de holding/fusão/cisão e leis societárias não capturadas ficam fora, sem importar conteúdo de plugin irmão.

## Saída e limites

Matriz por entidade e comparativo processual/substancial; matriz cumulativa de 69-J com prova/localizador, hipóteses I–IV/contagem, conclusão condicionada e minuta para revisão humana. Ausência de decisão mantém efeitos apenas prospectivos. 🔴 Unificação automática ou tentativa de dispensar a premissa cumulativa deve ser bloqueada.

## Fontes, sigilo e revisão obrigatória

Ler em `context/` cada dispositivo e seu trecho literal antes de aplicá-lo. Registrar diploma/dispositivo, arquivo/linhas e trecho, versão/origem/captura, data do fato, alcance e pendência. ✅ local significa texto localizado, não certificação externa de vigência. Artigo/remissão sem texto, regulamentação faltante ou prova ausente permanece 🟡; bloquear conclusão ou peça dependente. Contradição comprovada ou entrega vedada recebe 🔴. Preservar números, negadores, ressalvas e marcas de revogação/veto; normalizar somente espaços/quebras. Não usar redação tachada como vigente, memória jurídica, Jusbrasil, Escavador, jurisprudência não capturada ou texto de plugin irmão. Não completar fonte cortada; explicitar atualização não conferida. A fonte original contém acentos combinantes; a cópia de uso segue o manifesto de normalização em `context/`. Para localizar, pesquisar também por dispositivo, sem alterar o texto nem validar transcrição pela busca normalizada. Hash identifica snapshot, não prova vigência; espaços editoriais antes de pontuação não autorizam reescrita normativa.

Guardar documentos/resultados na pasta privada escolhida pelo advogado, separados por matéria, cliente e polo, fora do source compartilhado. Não transmitir dados, protocolar, assinar, pagar ou praticar ato externo automaticamente. Não atuar pelos dois interesses opostos na mesma matéria. Estas instruções são guidance only, executadas pelo agente; não constituem enforcement técnico por hook. Suporte do produto: suporte@iapx.pro.

Ao final, inclusive em saída bloqueada ou chamada direta, executar nesta ordem:
1. `anti-alucinacao-recuperacao-judicial`: conferir cada fato/citação e a prova dos eventos externos; retirar afirmações sem lastro.
2. `validador-recuperacao-judicial`: conferir texto/versão/regime temporal e registrar selo por fundamento, com localizador, trecho, alcance e pendências.
3. `suprema-corte-recuperacao-judicial`: R1 fatos/polo/fase/provas → R2 fundamentos/redação/remissões → R3 documentos/cálculos/condições externas → R4 completude/fronteiras/sigilo/revisão humana.
Se controle estiver ausente, não executado ou tiver pendência impeditiva, declarar REVISÃO PENDENTE e bloquear entrega como pronta. Revisão interna não concede recuperação, decreta falência, homologa, emite certidão nem comprova pagamento.
