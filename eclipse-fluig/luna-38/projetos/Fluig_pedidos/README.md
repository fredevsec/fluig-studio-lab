# Pedidos • Comercial

Alvo informado • Voyager 2.0.0. Processo wf_pedidos. Formulário local pedidos.

## Atribuições para conferir

- wf_pedidos • Pedidos • grp_gestao_comercial
- task7 • Validar pedido • grp_comercial_comercial
- task9 • Avaliar crédito • grp_comercial_credito
- task10 • Liberar expedição • grp_comercial_expedicao

A correção volta ao executor do início. A correção reenviada invalida as decisões anteriores. Confirmar histórico, grupo de gestores e acesso por unidade. Recusa cancela o fluxo.

## Ensaio em homologação

Abra a solicitação, salve rascunho, reabra e envie. Verifique cada etapa na ordem Validar pedido → Avaliar crédito → Liberar expedição. Em cada análise tente devolver sem motivo e confirme o bloqueio. Devolva com motivo e confira o retorno. Teste recusa e aprovação final em solicitações separadas. Confira a persistência e os participantes na Central de Tarefas.

O processo cobre decisões humanas. O objetivo “Pedido liberado” não implica execução automática em sistemas externos.

## Edição por etapa

Abertura e correção • Cliente, Produto, Quantidade, Preço.


Cada etapa decide e justifica. A correção preserva o motivo, limpa decisões e exige nova análise. Validar atribuições, prazos e permissões no servidor.
