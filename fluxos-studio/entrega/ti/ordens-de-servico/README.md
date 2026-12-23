# TI • Ordens de serviço

Acompanhar execução técnica

Vínculo local proposto • ordens_de_servico. Gestores • grp_gestao_ti.

## Atividades

- 0 ou 5 • Abertura. 6 • Corrigir e reenviar para a primeira análise.

- 7 • Planejador • Planejar serviço • grp_ti_planejador

- 9 • Técnico • Confirmar execução • grp_ti_tecnico

- 10 • Solicitante • Aceitar serviço • solicitante_transferivel

## Campos da abertura e correção

- equipamento • Equipamento

- servico • Serviço

- prazo • Prazo

## Teste de aceite

Aprovar na ordem indicada. Resultado esperado no negócio • Serviço aceito. Somente o fluxo interno está modelado. Nenhum dado é enviado a outros sistemas.

Recusar com motivo encerra com cancelamento. Devolver exige motivo. Reenviar limpa decisões e justificativas do formulário. Verificar histórico, papéis, prazos e auditoria antes de publicar.

Conferir o mecanismo solicitante_transferivel na correção. Ajustar grupos e expediente na homologação.