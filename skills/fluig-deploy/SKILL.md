---
name: fluig-deploy
description: "Preparar implantação, atualização ou rollback de formulários, datasets, workflows e widgets Fluig no Eclipse com Fluig Studio."
---

# Publicação e reversão

## Antes da exportação
Identifique origem, versão do pacote, build alvo, plugin e servidor selecionado no Studio. Preserve exportação anterior e inventário de dependências. Abra o .process no editor compatível e confira IDs, atribuições, condições, scripts e eventos de erro. Verifique identificadores publicados compartilhados antes de substituir componentes.

Monte a sequência a partir das dependências reais. Exemplo com consulta externa: serviço e grupos, dataset, formulário, processo, widget consumidor. Se mudar o contrato, mantenha coexistência até migrar consumidores. Trate separadamente a opção de versão do formulário e a conversão de solicitações. [TOTVS • conversão de solicitações](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56867200430995-Fluig-Plataforma-BPM-Processo-de-convers%C3%A3o-de-solicita%C3%A7%C3%B5es-n%C3%A3o-converte-os-formul%C3%A1rios).

## Publicação autorizada
Confirme destino e autorização antes de alterar o servidor. Registre componente, revisão local, versão publicada e resultado de cada verificação. Pare diante de incompatibilidade ou destino divergente. Teste uma tarefa aberta e outra nova. Em falha, preserve evidências, restaure o conjunto compatível conforme o plano aprovado e reconcilie operações externas. Reverter o pacote não desfaz registros no ERP.
