# Compras • Solicitação de compras

Justificar necessidade por centro de custo

Vínculo local proposto • solicitacao_de_compras. Gestores • grp_gestao_compras.

## Atividades

- 0 ou 5 • Abertura. 6 • Corrigir e reenviar para a primeira análise.

- 7 • Gestor • Aprovar necessidade • grp_compras_gestor

- 9 • Compras • Conferir requisição • grp_compras_compras

## Campos da abertura e correção

- produto • Produto

- quantidade • Quantidade

- centro_de_custo • Centro de custo

- justificativa • Justificativa

## Teste de aceite

Aprovar na ordem indicada. Resultado esperado no negócio • Requisição liberada. Somente o fluxo interno está modelado. Nenhum dado é enviado a outros sistemas.

Recusar com motivo encerra com cancelamento. Devolver exige motivo. Reenviar limpa decisões e justificativas do formulário. Verificar histórico, papéis, prazos e auditoria antes de publicar.

Conferir o mecanismo solicitante_transferivel na correção. Ajustar grupos e expediente na homologação.