# Financeiro • Contas a pagar

[Abrir simulação](../../index.html#financeiro/contas-a-pagar) · [Contrato local](projeto.json)

Evitar títulos duplicados. Estimativa inicial de 6 a 12 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Fiscal → Financeiro → Tesouraria → Título liberado

## Entradas obrigatórias

- Título — texto
- Valor — reais positivos com até duas casas
- Vencimento — data

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Título liberado” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [C07](../../../../knowledge/fichas/C07.md) · [R15](../../../../knowledge/fichas/R15.md)
