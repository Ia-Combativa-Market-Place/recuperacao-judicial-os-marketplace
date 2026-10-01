---
name: recuperacao-judicial-install
description: "Esta skill deve ser usada pelo advogado do devedor ou do credor para instalar, configurar ou iniciar o recuperacao-judicial-os, selecionar pasta privada e preferências. Atende /recuperacao-judicial-install; não recebe dossiê nem certifica cabimento."
---

# Instalação — recuperação judicial

## Passo 0 — Pasta privada

Orientar escolha de pasta **CoWork OS**: Windows `C:\CoWork OS`; Mac, pasta `CoWork OS` na pasta do usuário pelo Finder. Pedir seleção no Cowork e concessão de acesso, sem prometer acesso já concedido. Não varrer pastas, mover documentos ou coletar documentos do caso durante instalação.

Verificar caminho informado: fora do source e de repositórios compartilhados, com acesso autorizado. Se inválido, interromper gravação e orientar outra pasta. Clientes e matérias ficam separados; preferência de polo não autoriza atuação pelos adversários.

## Configuração

Usar **AskUserQuestion** nas listas fechadas, até quatro botões por pergunta. Sem ferramenta, explicar e oferecer escolhas numeradas sem fingir botões. Caminho, nome/OAB opcionais, e-mail e UF são texto livre; não inventar credenciais.

1. Colher caminho e confirmar acesso.
2. Perfil: **Advogado do devedor**, **Advogado do credor**, **Outro papel**, **Ainda não definido**. Esclarecer os dois últimos; AJ não é público deste produto.
3. Preferência inicial: **Pedido/processamento**, **Créditos**, **Plano/AGC**, **Ainda não sei**. Preferência não fixa polo de todo caso.
4. Tom: **Objetivo**, **Didático**, **Técnico**. Revisão R1→R4 permanece ligada.
5. Mostrar resumo e oferecer **Confirmar**, **Corrigir**, **Não salvar**. Só depois de confirmado e com acesso, salvar perfil mínimo na pasta privada; ler/reconciliar arquivo existente antes, sem sobrescrever por presunção. Sem acesso, resumo na conversa e persistência pendente, nunca arquivo vazio simulando configuração.

## Primeiro uso

Orientar `/recuperacao-judicial-master` com cliente/polo, tipo de devedor, objetivo, fase, processo/juízo, datas e atos reais, além dos documentos pertinentes na matéria privada. Rural/AJ fora do recorte; não exigir aquisição complementar. RJ do produtor rural (inclusive defesa do credor) e sujeição agro especializada: remeter internamente ao `agrario-adv-os`, sem peça rural substituta. Na resposta ao cliente, indicar atuação especializada em Direito Agrário, sem cross-sell ou exigência de compra e sem presumir plugin instalado. Caso misto só continua no componente empresarial comprovadamente separável; sem separação segura, `PENDENTE DE ENQUADRAMENTO`.

Verificar presença local de master, triagem, guard, validador e Suprema Corte antes de afirmar disponibilidade; ausências são dependências. Instalação não analisa caso nem emite selo jurídico. Não prometer URL, publicação, sincronização ou acesso não comprovados. Fechar com configuração efetiva, caminho e próxima ação. Suporte: **luis@sbroggio.io**. Controles jurídicos são **Guidance only**, não hook.
