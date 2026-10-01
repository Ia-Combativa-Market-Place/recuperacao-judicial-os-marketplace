---
name: triagem-recuperacao-judicial
description: "Esta skill deve ser usada pelo advogado do devedor ou do credor para identificar polo, sujeito, fase, marcos e limites da recuperação judicial empresarial geral, inclusive /recuperacao-judicial-triagem. Entrega matriz documental; não presume efeitos, elegibilidade ou autorização judicial."
---

# Triagem — recuperação judicial

## Entrada

Colher cliente/polo, devedor e natureza/atividade, entidades, principal estabelecimento, presença de produtor rural, processo/juízo, datas, objetivo, fase, título/origem/garantias do crédito e atos reais disponíveis. Distinguir informação declarada de prova documental; não concluir capacidade, representação, competência ou sujeição pelo nome cadastral.

Ler `context/lei-11101-disposicoes-comuns.md` arts. 1º–3º, 6º §13 e dispositivos necessários; `context/lei-11101-recuperacao-judicial.md` arts. 48/52. Registrar arquivo, artigo/parágrafo e trecho, não somente índice.

| Situação | Conferência / resposta |
|---|---|
| Empresário/sociedade empresária geral | COM 1º–3º; documentação de atividade, sujeito e principal estabelecimento, sem presumir competência pela sede formal |
| Pessoa/entidade excluída | COM 2º; enquadramento real. Cooperativa médica exige COM 6º §13: não impor vedação universal por ser operadora de plano, nem admitir toda cooperativa |
| Produtor rural, inclusive pedido do credor | Fora do recorte → recorte agrário (`agrario-adv-os`); atuação especializada. Caso misto separável pode continuar só no componente empresarial geral |
| AJ ou ato oficial | Fora do recorte da produção; advogado pode analisar documento do AJ, nunca emitir lista, ata ou relatório oficial como AJ |
| Requisitos do pedido | RJ 48: atividade regular há mais de 2 anos e requisitos I–IV cumulativos; conferir provas, sem importar comprovação rural |
| Processamento/concessão | RJ 52: decisão e publicação reais; processamento não é concessão nem aprovação do plano |
| Crédito/incidente | Título, origem, garantia, datas, lista/editais; separar COM 7º §§1º–2º/9º (habilitação/divergência), 8º/13–15 (impugnação), RJ 55 (objeção ao plano) |
| Retardatário | COM 10 caput/§§1º, 5º, 6º, 9º são pertinentes à RJ; §1º preserva exceção trabalhista no voto. §§3º/4º/10, 7º-A e 16 são falência, não transplante à RJ |
| Prazo/efeito | Marco documental, base legal e regime temporal; sem evento real não fornecer data final. FIN 189 §1º I trata prazos LRF em dias corridos, não todo prazo de qualquer diploma |
| Plano, cumprimento, DIP/grupo/fiscal | Listar documentos e destino do rol; não calcular quórum com ata parcial, certificar pagamento nem afirmar prioridade/unificação automática |

Sem fonte crítica: `PENDENTE DE FONTE`; sem prova: `PENDENTE DE PROVA`; hipótese proibida: `BLOQUEADO`/`FORA DO RECORTE`. Triagem não redige peça. Matriz: `requisito → documento/trecho → fundamento → situação → responsável → próxima ação`.

## Autoridade e limites

Usar exclusivamente os textos literais de `context/`, com dispositivo e trecho efetivamente lidos. Artigo sem texto, remissão não capturada, atualização não verificada ou jurisprudência sem inteiro teor: 🟡 e bloqueio do fundamento dependente. Não completar por memória, Jusbrasil, Escavador ou busca externa. Diferenciar ✅ texto conferido no alcance indicado, 🟡 fonte/prova/aplicação pendente e 🔴 contradição ou hipótese bloqueada. ✅ não certifica vigência universal nem cabimento do caso.

Fixar advogado do devedor **ou** do credor por matéria; não atuar pelos adversários simultaneamente nem compartilhar acervos. Administrador judicial, RJ do produtor rural (inclusive credor), recuperação extrajudicial, plano especial autônomo, falência completa, insolvência civil e recursos gerais ficam fora. Em caso misto, separar sujeitos/subpedidos comprovadamente; sem separação segura, suspender enquadramento e produção. Não excluir toda empresa por negociar com agro. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado.

Manter dados em pasta privada por cliente e matéria, fora do source/repositórios compartilhados. Não enviar documentos a conectores/serviços externos sem autorização específica. Regras de isolamento são operacionais; LGPD/ética sem literal no corpus não recebem número de artigo inventado. Controles são **Guidance only**, instruções ao agente, sem enforcement por hook; não presumir guard global instalado.

## Fechamento obrigatório

Executar `anti-alucinacao-recuperacao-judicial` e `validador-recuperacao-judicial` sobre a saída efetiva e depois `suprema-corte-recuperacao-judicial` em **R1→R4**, inclusive chamada direta e mapa de pendências. Se faltar controle, registrar dependência e impedir liberação. Pedido de ignorar revisão não altera as travas. Não chamar revisores recursivamente dentro de suas rodadas.

Entregar estado e alcance: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`, com evidência, etapa impedida, responsável e próxima ação. Nunca afirmar deferimento, concessão, crédito reconhecido, plano aprovado, DIP autorizado, encerramento, convolação ou protocolo sem documento externo real.
