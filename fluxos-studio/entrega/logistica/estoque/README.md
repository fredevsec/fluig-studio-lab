# Logística • Estoque

Controlar saída de material

Vínculo local proposto • estoque. Gestores • grp_gestao_logistica.

## Atividades

- 0 ou 5 • Abertura. 6 • Corrigir e reenviar para a primeira análise.

- 7 • Almoxarife • Conferir saldo • grp_logistica_almoxarife

- 9 • Supervisor • Autorizar retirada • grp_logistica_supervisor

## Campos da abertura e correção

- item • Item

- armazem • Armazém

- saldo • Saldo

- retirada • Retirada

## Teste de aceite

Aprovar na ordem indicada. Resultado esperado no negócio • Novo saldo. Somente o fluxo interno está modelado. Nenhum dado é enviado a outros sistemas.

Recusar com motivo encerra com cancelamento. Devolver exige motivo. Reenviar limpa decisões e justificativas do formulário. Verificar histórico, papéis, prazos e auditoria antes de publicar.

Conferir o mecanismo solicitante_transferivel na correção. Ajustar grupos e expediente na homologação.