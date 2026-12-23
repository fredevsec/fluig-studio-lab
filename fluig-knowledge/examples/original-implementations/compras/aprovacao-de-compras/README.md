# Compras • Aprovação de compras

[Abrir simulação](../../index.html#compras/aprovacao-de-compras) · [Contrato local](projeto.json)

Registrar decisão de compra. Estimativa inicial de 7 a 14 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Gestor → Diretoria → Compras → Pedido simulado

## Entradas obrigatórias

- Requisição — texto
- Proposta — texto
- Total — reais positivos com até duas casas
- ERP — RM ou Protheus

## Regras e aceite

Simular escolha RM ou Protheus sem enviar movimento. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Pedido simulado” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [R15](../../../../knowledge/fichas/R15.md) · [R16](../../../../knowledge/fichas/R16.md) · [R18](../../../../knowledge/fichas/R18.md)
