# Recuperação Judicial OS

Versão 0.1.1 · IA Combativa · Suporte: suporte@iapx.pro.

Apoio ao advogado do devedor ou do credor na recuperação judicial empresarial geral: **26 skills e 17 comandos**, com corpus local, documentação de provas e fontes e minutas para revisão humana. Selecione um interesse por matéria, sem compartilhar acervos entre adversários.

## Instalação e primeiro uso

No Claude Desktop, abra a área de plugins do Cowork, adicione o marketplace `https://github.com/Ia-Combativa-Market-Place/recuperacao-judicial-os-marketplace` e instale **recuperacao-judicial-os**. Execute `/recuperacao-judicial-install` para configurar pasta privada e perfil. Apresente os fatos, polo, fase, objetivo e documentos pertinentes ao `/recuperacao-judicial-master`.

## Camadas

- C0: instalação, master, triagem, anti-alucinação, validador e Suprema Corte (6).
- C1: requisitos, dossiê, inicial, defesa do credor no processamento e stay (5).
- C2: sujeição/classificação, habilitação, divergência e impugnação de créditos (4).
- C3: plano, objeção, voto/representação, AGC/quóruns e cram down (5).
- C4: cumprimento, encerramento e convolação delimitada (3).
- C5: DIP, consolidação de grupo e quadro fiscal (3).

## Limites

Administrador judicial não é público atendido. Recuperação judicial do produtor rural (inclusive pelo credor), recuperação extrajudicial, plano especial autônomo, falência completa, insolvência civil e recursos gerais ficam fora. Questões rurais exigem atuação especializada em Direito Agrário, sem compra complementar obrigatória. Caso misto só prossegue no componente empresarial comprovadamente separável.

O produto não preside AGC, vota, assina, protocola ou emite lista/ata oficial. Não substitui advogado, contador, perito ou decisões dos órgãos competentes. Convolação termina na minuta/análise, sem administrar massa; DIP não entrega contrato B2B genérico e consolidação não entrega holding/fusão.

O corpus em `context/` é uma cópia derivada em NFC do snapshot de 01/10/2026. Consulte `context/INDICE.md`, `context/manifesto-captura.json` e `context/NORMALIZACAO.md` para origem, hashes e limites. Presença de texto não prova vigência ou aplicabilidade; dispositivos tachados não podem ser tratados como vigentes. Artigo, remissão ou prova ausente bloqueia a etapa dependente. Requisitos formais subsidiários faltantes impedem inicial completa.

O master e as rotas jurídicas diretas instruem anti-alucinação, validador e Suprema Corte R1→R4 sobre a saída efetiva. Esses controles são instruções ao agente, com revisão humana final; não há enforcement automático por hook. O SessionStart apenas exibe orientação por `echo`.

Guarde dados em pasta privada por cliente, matéria e polo, fora do source e de repositórios compartilhados. Serviços externos exigem autorização específica. Saídas: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`, sem promessa de ato externo ou resultado.

## Licença e suporte

Licença comercial de uso em [LICENCA](LICENCA). Suporte técnico: suporte@iapx.pro, por 90 dias conforme a licença. A URL de instalação indica o destino do produto; disponibilidade e sincronização dependem da publicação e verificação pelo titular.
