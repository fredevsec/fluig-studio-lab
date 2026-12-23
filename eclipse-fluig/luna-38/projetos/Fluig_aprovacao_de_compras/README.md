# Aprovação de compras • Compras

Alvo informado • Voyager 2.0.0. Processo wf_aprovacao_de_compras. Formulário local aprovacao_de_compras.

## Atribuições para conferir

- wf_aprovacao_de_compras • Aprovação de compras • grp_gestao_compras
- task7 • Revisar proposta • grp_compras_gestor
- task9 • Autorizar compra • grp_compras_diretoria
- task10 • Conferir pedido • grp_compras_compras

A correção volta ao executor do início. A correção reenviada invalida as decisões anteriores. Confirmar histórico, grupo de gestores e acesso por unidade. Recusa cancela o fluxo.

## Ensaio em homologação

Abra a solicitação, salve rascunho, reabra e envie. Verifique cada etapa na ordem Revisar proposta → Autorizar compra → Conferir pedido. Em cada análise tente devolver sem motivo e confirme o bloqueio. Devolva com motivo e confira o retorno. Teste recusa e aprovação final em solicitações separadas. Confira a persistência e os participantes na Central de Tarefas.

O processo cobre decisões humanas. O objetivo “Pedido simulado” não implica execução automática em sistemas externos.

## Edição por etapa

Abertura e correção • Requisição, Proposta, Total, ERP.


Cada etapa decide e justifica. A correção preserva o motivo, limpa decisões e exige nova análise. Validar atribuições, prazos e permissões no servidor.
