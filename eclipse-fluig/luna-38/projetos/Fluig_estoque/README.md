# Estoque • Logística

Alvo informado • Voyager 2.0.0. Processo wf_estoque. Formulário local estoque.

## Atribuições para conferir

- wf_estoque • Estoque • grp_gestao_logistica
- task7 • Conferir saldo • grp_logistica_almoxarife
- task9 • Autorizar retirada • grp_logistica_supervisor

A correção volta ao executor do início. A correção reenviada invalida as decisões anteriores. Confirmar histórico, grupo de gestores e acesso por unidade. Recusa cancela o fluxo.

## Ensaio em homologação

Abra a solicitação, salve rascunho, reabra e envie. Verifique cada etapa na ordem Conferir saldo → Autorizar retirada. Em cada análise tente devolver sem motivo e confirme o bloqueio. Devolva com motivo e confira o retorno. Teste recusa e aprovação final em solicitações separadas. Confira a persistência e os participantes na Central de Tarefas.

O processo cobre decisões humanas. O objetivo “Novo saldo” não implica execução automática em sistemas externos.

## Edição por etapa

Abertura e correção • Item, Armazém, Saldo, Retirada.


Cada etapa decide e justifica. A correção preserva o motivo, limpa decisões e exige nova análise. Validar atribuições, prazos e permissões no servidor.
