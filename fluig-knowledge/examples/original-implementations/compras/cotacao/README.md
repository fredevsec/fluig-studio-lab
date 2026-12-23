# Compras • Cotação

[Abrir simulação](../../index.html#compras/cotacao) · [Contrato local](projeto.json)

Comparar ofertas equivalentes por item. Estimativa inicial de 8 a 16 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Comprador → Analista → Menor total por item

## Entradas obrigatórias

- Item — texto
- Quantidade — inteiro positivo
- Fornecedor A — texto
- Unitário A — reais positivos com até duas casas
- Fornecedor B — texto
- Unitário B — reais positivos com até duas casas

## Regras e aceite

Exigir parceiros distintos. Comparar preço unitário vezes quantidade, sem frete ou tributos. Mostrar empate sem escolher vencedor. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Menor total por item” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [R03](../../../../knowledge/fichas/R03.md)
