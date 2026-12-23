# Reembolsos • Financeiro

Alvo informado • Voyager 2.0.0. Processo wf_reembolsos. Formulário local reembolsos.

## Atribuições para conferir

- wf_reembolsos • Reembolsos • grp_gestao_financeiro
- task7 • Aprovar despesa • grp_financeiro_gestor
- task9 • Conferir comprovante • grp_financeiro_financeiro

A correção volta ao executor do início. A correção reenviada invalida as decisões anteriores. Confirmar histórico, grupo de gestores e acesso por unidade. Recusa cancela o fluxo.

## Ensaio em homologação

Abra a solicitação, salve rascunho, reabra e envie. Verifique cada etapa na ordem Aprovar despesa → Conferir comprovante. Em cada análise tente devolver sem motivo e confirme o bloqueio. Devolva com motivo e confira o retorno. Teste recusa e aprovação final em solicitações separadas. Confira a persistência e os participantes na Central de Tarefas.

O processo cobre decisões humanas. O objetivo “Reembolso validado” não implica execução automática em sistemas externos.

## Edição por etapa

Abertura e correção • Despesa, Valor, Comprovante.


Cada etapa decide e justifica. A correção preserva o motivo, limpa decisões e exige nova análise. Validar atribuições, prazos e permissões no servidor.
