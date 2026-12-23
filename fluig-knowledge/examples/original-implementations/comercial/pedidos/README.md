# Comercial • Pedidos

[Abrir simulação](../../index.html#comercial/pedidos) · [Contrato local](projeto.json)

Conferir condições de venda. Estimativa inicial de 7 a 14 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Comercial → Crédito → Expedição → Pedido liberado

## Entradas obrigatórias

- Cliente — texto
- Produto — texto
- Quantidade — inteiro positivo
- Preço — reais positivos com até duas casas

## Regras e aceite

Multiplicar quantidade pelo preço unitário. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Pedido liberado” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [R09](../../../../knowledge/fichas/R09.md)
