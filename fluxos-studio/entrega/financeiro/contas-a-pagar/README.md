# Financeiro • Contas a pagar

Evitar títulos duplicados

Vínculo local proposto • contas_a_pagar. Gestores • grp_gestao_financeiro.

## Atividades

- 0 ou 5 • Abertura. 6 • Corrigir e reenviar para a primeira análise.

- 7 • Fiscal • Verificar nota fiscal • grp_financeiro_fiscal

- 9 • Financeiro • Validar vencimento • grp_financeiro_financeiro

- 10 • Tesouraria • Liberar título • grp_financeiro_tesouraria

## Campos da abertura e correção

- titulo • Título

- valor • Valor

- vencimento • Vencimento

## Teste de aceite

Aprovar na ordem indicada. Resultado esperado no negócio • Título liberado. Somente o fluxo interno está modelado. Nenhum dado é enviado a outros sistemas.

Recusar com motivo encerra com cancelamento. Devolver exige motivo. Reenviar limpa decisões e justificativas do formulário. Verificar histórico, papéis, prazos e auditoria antes de publicar.

Conferir o mecanismo solicitante_transferivel na correção. Ajustar grupos e expediente na homologação.