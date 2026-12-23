# Cotação • Compras

Alvo informado • Voyager 2.0.0. Processo wf_cotacao. Formulário local cotacao.

## Atribuições para conferir

- wf_cotacao • Cotação • grp_gestao_compras
- task7 • Coletar ofertas • grp_compras_comprador
- task9 • Comparar preços • grp_compras_analista

A correção volta ao executor do início. A correção reenviada invalida as decisões anteriores. Confirmar histórico, grupo de gestores e acesso por unidade. Recusa cancela o fluxo.

## Ensaio em homologação

Abra a solicitação, salve rascunho, reabra e envie. Verifique cada etapa na ordem Coletar ofertas → Comparar preços. Em cada análise tente devolver sem motivo e confirme o bloqueio. Devolva com motivo e confira o retorno. Teste recusa e aprovação final em solicitações separadas. Confira a persistência e os participantes na Central de Tarefas.

O processo cobre decisões humanas. O objetivo “Menor total por item” não implica execução automática em sistemas externos.

## Edição por etapa

Abertura e correção • Item, Quantidade.

Primeira análise • Fornecedor A, Unitário A, Fornecedor B, Unitário B. Após correção, preencher novamente.

Cada etapa decide e justifica. A correção preserva o motivo, limpa decisões e exige nova análise. Validar atribuições, prazos e permissões no servidor.
