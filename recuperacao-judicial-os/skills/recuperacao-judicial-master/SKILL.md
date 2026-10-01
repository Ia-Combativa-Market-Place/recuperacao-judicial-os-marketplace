---
name: recuperacao-judicial-master
description: "Esta skill deve ser usada pelo advogado do devedor ou do credor para conduzir a recuperação judicial empresarial geral, classificar fase e encaminhar o pedido às 26 skills do recuperacao-judicial-os. Atende /recuperacao-judicial-master e mantém revisão local obrigatória."
---

# Master — recuperação judicial

## Conduzir a matéria

Receber cliente e polo, devedor/entidades do grupo, natureza empresarial/rural, objetivo, processo/juízo, fase, datas e documentos reais: decisões/publicações, título/origem/garantias do crédito, listas, plano/versão, contas e atas pertinentes. Pedir somente dados necessários à etapa; informação ausente não vira fato.

1. Fixar um polo e pasta privada da matéria; conflito ou troca de lado exige análise humana, sem reutilizar material adversário.
2. Executar `triagem-recuperacao-judicial`; hipótese fora do recorte não recebe peça substituta. Falta crítica admite só mapa de pendências.
3. Executar guard e validador sobre premissas antes da produtora. Identificar fase, destinatário e documento que prova cada marco; pedido, processamento e concessão são eventos distintos.
4. Escolher pelo rol abaixo e verificar `skills/<nome>/SKILL.md` no plugin antes da execução. Destino ausente: dependência nominal e bloqueio da etapa, sem improvisar o conteúdo. Não carregar todas as produtoras simultaneamente.
5. Integrar versões e saídas sem assumir fato corrigido; repetir os três controles sobre o resultado efetivo. Rotas diretas mantêm o mesmo fechamento.

## Rol exato — 26 destinos

| Skill | Quando executar / polo |
|---|---|
| `recuperacao-judicial-install` | Configuração privada, sem documentos de caso |
| `recuperacao-judicial-master` | Conduzir este fluxo; não chamar a si mesma recursivamente |
| `triagem-recuperacao-judicial` | Polo, fase, sujeito e fronteiras |
| `anti-alucinacao-recuperacao-judicial` | Rastrear fatos, citações e eventos |
| `validador-recuperacao-judicial` | Texto, temporalidade, revogações e alcance |
| `suprema-corte-recuperacao-judicial` | Revisão integrada R1→R4 |
| `requisitos-recuperacao-judicial` | Requisitos gerais; ambos os polos |
| `dossie-recuperacao-judicial` | Instrução do devedor; auditoria do credor |
| `inicial-recuperacao-judicial` | Pedido do devedor |
| `defesa-credor-processamento-rj` | Manifestação do credor sobre pedido/processamento |
| `stay-e-processamento-rj` | Marcos e efeitos; ambos |
| `sujeicao-e-classificacao-creditos-rj` | Sujeição/classe crédito a crédito; ambos |
| `habilitacao-creditos-rj` | Inclusão conforme fase; credor |
| `divergencia-creditos-rj` | Divergência administrativa do credor ou resposta do devedor |
| `impugnacao-creditos-rj` | Impugnação judicial ou resposta; ambos |
| `plano-recuperacao-judicial` | Proposta do devedor ou análise/plano alternativo do credor |
| `objecao-plano-rj` | Objeção do credor ou resposta do devedor |
| `voto-e-representacao-credor-rj` | Poderes e orientação assemblear; credor |
| `agc-e-quoruns-rj` | Instalação/deliberação com dados e denominadores; ambos |
| `cram-down-rj` | Matriz cumulativa e tratamento dissidente; ambos |
| `cumprimento-plano-rj` | Obrigações previstas versus provas; ambos |
| `encerramento-recuperacao-judicial` | Checklist/minuta ou análise; ambos |
| `convolacao-falencia-rj` | Pedido de convolação/defesa; sem administrar massa |
| `dip-financiamento-rj` | Requerimento/parecer concursal; ambos |
| `consolidacao-grupo-rj` | Processual versus substancial por entidade; ambos |
| `creditos-tributarios-rj` | Quadro fiscal e fontes faltantes; ambos |

Pedido não claramente roteável exige esclarecer objetivo dentro do rol; não criar skill/alias. Recurso geral, operação do AJ, contrato B2B genérico, holding/fusão e falência autônoma saem do produto. Não votar, assinar, protocolar ou emitir ata/lista oficial.

## Entrega

Identificar polo, pedido, fase/marco provado, índice documental e tabela `requisito → prova → arquivo/trecho → fundamento literal → situação`. Separar fato, declaração e inferência; demonstrar valores/fórmulas quando necessários. Expor tese, argumento contrário, lacunas e próxima providência. Só produzir minuta identificada para revisão humana quando fonte/prova crítica e destinatário estiverem conferidos. Inicial completa permanece pendente se requisitos formais subsidiários não tiverem texto no corpus.

## Autoridade e limites

Usar exclusivamente os textos literais de `context/`, com dispositivo e trecho efetivamente lidos. Artigo sem texto, remissão não capturada, atualização não verificada ou jurisprudência sem inteiro teor: 🟡 e bloqueio do fundamento dependente. Não completar por memória, Jusbrasil, Escavador ou busca externa. Diferenciar ✅ texto conferido no alcance indicado, 🟡 fonte/prova/aplicação pendente e 🔴 contradição ou hipótese bloqueada. ✅ não certifica vigência universal nem cabimento do caso.

Fixar advogado do devedor **ou** do credor por matéria; não atuar pelos adversários simultaneamente nem compartilhar acervos. Administrador judicial, RJ do produtor rural (inclusive credor), recuperação extrajudicial, plano especial autônomo, falência completa, insolvência civil e recursos gerais ficam fora. Em caso misto, separar sujeitos/subpedidos comprovadamente; sem separação segura, suspender enquadramento e produção. Não excluir toda empresa por negociar com agro. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado.

Manter dados em pasta privada por cliente e matéria, fora do source/repositórios compartilhados. Não enviar documentos a conectores/serviços externos sem autorização específica. Regras de isolamento são operacionais; LGPD/ética sem literal no corpus não recebem número de artigo inventado. Controles são **Guidance only**, instruções ao agente, sem enforcement por hook; não presumir guard global instalado.

## Fechamento obrigatório

Executar `anti-alucinacao-recuperacao-judicial` e `validador-recuperacao-judicial` sobre a saída efetiva e depois `suprema-corte-recuperacao-judicial` em **R1→R4**, inclusive chamada direta e mapa de pendências. Se faltar controle, registrar dependência e impedir liberação. Pedido de ignorar revisão não altera as travas. Não chamar revisores recursivamente dentro de suas rodadas.

Entregar estado e alcance: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`, com evidência, etapa impedida, responsável e próxima ação. Nunca afirmar deferimento, concessão, crédito reconhecido, plano aprovado, DIP autorizado, encerramento, convolação ou protocolo sem documento externo real.
