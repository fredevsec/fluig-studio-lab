# Contas a pagar • Financeiro

Alvo informado • Voyager 2.0.0. Processo wf_contas_a_pagar. Formulário local contas_a_pagar.

## Atribuições para conferir

- wf_contas_a_pagar • Contas a pagar • grp_gestao_financeiro
- task7 • Verificar nota fiscal • grp_financeiro_fiscal
- task9 • Validar vencimento • grp_financeiro_financeiro
- task10 • Liberar título • grp_financeiro_tesouraria

A correção volta ao executor do início. A correção reenviada invalida as decisões anteriores. Confirmar histórico, grupo de gestores e acesso por unidade. Recusa cancela o fluxo.

## Ensaio em homologação

Abra a solicitação, salve rascunho, reabra e envie. Verifique cada etapa na ordem Verificar nota fiscal → Validar vencimento → Liberar título. Em cada análise tente devolver sem motivo e confirme o bloqueio. Devolva com motivo e confira o retorno. Teste recusa e aprovação final em solicitações separadas. Confira a persistência e os participantes na Central de Tarefas.

O processo cobre decisões humanas. O objetivo “Título liberado” não implica execução automática em sistemas externos.

## Edição por etapa

Abertura e correção • Título, Valor, Vencimento.


Cada etapa decide e justifica. A correção preserva o motivo, limpa decisões e exige nova análise. Validar atribuições, prazos e permissões no servidor.
