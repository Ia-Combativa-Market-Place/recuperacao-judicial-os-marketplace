---
name: validador-recuperacao-judicial
description: "Esta skill deve ser usada pelo advogado do devedor ou do credor para conferir dispositivo, texto, redação, temporalidade, revogação, remissões e alcance de cada fundamento no recuperacao-judicial-os. Emite selo rastreável e bloqueia base sem texto; não prova fatos nem decide o caso."
---

# Validador normativo — recuperação judicial

## Entrada e matriz

Receber versão efetiva, saída do guard, datas de pedido/concessão/fatos e fundamentos; ler dispositivo inteiro pertinente no corpus, não só cabeçalho. Registrar `diploma/dispositivo → arquivo/linhas e trecho literal → URL/versão/captura → data do caso → revogações/remissões → destinatário/alcance → selo → pendência/etapa impedida`. Conferir manifesto/hash quando disponível; sem eles, integridade não certificada. Snapshot não prova atualização externa, decisão suspensiva ou aplicação universal. Datas/linhas do índice precisam de reconferência física.

## Travas normativas

| Arquivo em `context/` | Conferência obrigatória |
|---|---|
| `lei-11101-disposicoes-comuns.md` 1º–3º/6º §13 | Sujeito, competência e cooperativa médica; preservar exceção, não vedar universalmente operadora/cooperativa |
| `lei-11101-recuperacao-judicial.md` 48/51/51-A/52 | Requisitos cumulativos e documentos; rural fora; constatação não é viabilidade; pedido/processamento/concessão distintos |
| Comuns 6º §§1º/2º/4º/4º-A/7º-A/7º-B/12; RJ 52 III | 6º §7º está revogado; remissão do 52 III ao §7º é histórica e não o revive. Conferir exceções vivas nos §§1º, 2º, 7º-A e 7º-B; não editar literal do 52. Stay não suspende universalmente fiscal/fiduciário |
| Comuns 7º §§1º–2º/8º/9º/10/13–15 | Habilitação/divergência administrativa versus impugnação judicial; caput do 10 comum; §§1º/5º/6º/9º pertinentes à RJ. §§3º/4º/10 do 10 e arts. 7º-A/16 são falência, não regra RJ |
| RJ 53/54 | Plano/anexos profissionais. 54 caput e §1º têm alcances próprios; §2º I–III cumulativos: garantias julgadas suficientes, aprovação trabalhista na forma do 45 §2º e integralidade. Não importar extensão sem todas as condições nem achatar crédito estritamente salarial em crédito trabalhista genérico |
| RJ 55/56 §§4º–8º/56-A/58-A; comuns 6º §4º-A | Plano alternativo: 56 §6º I–VI cumulativos; somente III a/b é alternativo, **mais de** 25% do total sujeito ou **mais de** 35% dos presentes. Rejeição não gera convolação presumida; conferir mecanismo e ato judicial |
| Comuns 35–46/41/45/45-A; RJ 58 §§1º–2º | Instalação versus deliberação; classes I/IV por cabeça, II/III cabeça e valor no alcance literal. Cram down I+II+III cumulativos e §2º, sem aprovação por soma única. 58 §1º III: mais de 1/3 dos credores da classe que rejeitou, computados pelo 45 §§1º–2º. 45 §3º: credor sem alteração do valor ou das condições originais de pagamento não vota nem compõe quórum de deliberação; não excluir automaticamente da instalação. Arts. 83/84 não são classes de AGC |
| RJ 61–63; `lei-11101-convolacao-falencia.md` 73 | Cumprimento, encerramento e convolação têm hipóteses próprias; encerramento sem QGC pode ser possível. Não confundir supervisão com quitação, hipótese com sentença |
| RJ 69-A–69-F/69-G–69-L; `lei-11101-compilada-integral.md` 84 I-B | DIP: condições, desembolso efetivo, garantias e limites, não prioridade irrestrita. Grupo não unifica automaticamente: 69-J interconexão/confusão no alcance do caput **e** no mínimo duas hipóteses I–IV, excepcionalidade/ato judicial; 69-I preserva independência processual |
| `lei-11101-disposicoes-finais.md` 189/191/193-A | Prazos LRF em dias corridos; identificar marco/publicação e exceções. CPC não capturado não permite calendário final inventado |
| `lei-14112-transitorias.md` 5º–7º | Aplicação imediata com restrições do 5º §1º I–IV, revogações e vigência; data de ajuizamento/concessão necessária, sem reforma uniforme a qualquer processo |
| `cpc-recuperacao.md` 139/300/305/313/1.015 p.u. | 305 existe: cautelar antecedente, inclusive remissão a 303 não capturado. Conferir endereço atual; não repetir mapa que o omite. Art. 1.015 capturado só no p.u., sem catálogo geral de recursos |
| RJ 57/68; `ctn-recuperacao.md` 155-A/187/191-A; `lei-10522-parcelamento-rj.md` 10-A–10-C | Apenas alcance federal capturado; redação histórica tachada não vigente. CTN 151/205/206, regulamentação/Lei 13.988/10.522 art.14 sem texto: 🟡; não criar certidão/parcelamento nacional universal |

Também 🟡 sem textos: CPC 69/805/319/320 e calendário pertinente; Lei 6.404/disciplinas contábeis; Lei 4.728 art.75 §§3º–4º; fontes fiscais locais; LGPD/ética; jurisprudência. Remissão não é captura. Lacuna crítica bloqueia peça/fundamento dependente; mapa explicitamente parcial pode continuar.

## Saída

✅ somente texto conferido no alcance; 🟡 fonte/prova/atualização/aplicação pendente; 🔴 texto superado, contradição ou hipótese vedada. Não classificar VETADO como revogado nem usar nenhum dos dois como regra vigente. Preservar literal com marca histórica e separar interpretação. Encaminhar matriz à `suprema-corte-recuperacao-judicial` R1→R4 na cadeia; quando chamado por ela, devolver ao chamador sem recursão. Não transformar selo normativo em cabimento/decisão/prova.

## Autoridade e limites

Usar exclusivamente os textos literais de `context/`, com dispositivo e trecho efetivamente lidos. Artigo sem texto, remissão não capturada, atualização não verificada ou jurisprudência sem inteiro teor: 🟡 e bloqueio do fundamento dependente. Não completar por memória, Jusbrasil, Escavador ou busca externa. Diferenciar ✅ texto conferido no alcance indicado, 🟡 fonte/prova/aplicação pendente e 🔴 contradição ou hipótese bloqueada. ✅ não certifica vigência universal nem cabimento do caso.

Fixar advogado do devedor **ou** do credor por matéria; não atuar pelos adversários simultaneamente nem compartilhar acervos. Administrador judicial, RJ do produtor rural (inclusive credor), recuperação extrajudicial, plano especial autônomo, falência completa, insolvência civil e recursos gerais ficam fora. Em caso misto, separar sujeitos/subpedidos comprovadamente; sem separação segura, suspender enquadramento e produção. Não excluir toda empresa por negociar com agro. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado.

Manter dados em pasta privada por cliente e matéria, fora do source/repositórios compartilhados. Não enviar documentos a conectores/serviços externos sem autorização específica. Regras de isolamento são operacionais; LGPD/ética sem literal no corpus não recebem número de artigo inventado. Controles são **Guidance only**, instruções ao agente, sem enforcement por hook; não presumir guard global instalado.
