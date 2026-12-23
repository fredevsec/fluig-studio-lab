# Portais • Portal de notas fiscais

[Abrir simulação](../../index.html#portais/portal-de-notas-fiscais) · [Contrato local](projeto.json)

Conferir nota enviada. Estimativa inicial de 10 a 20 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Fiscal → Financeiro → Nota recebida

## Entradas obrigatórias

- Fornecedor — texto
- Número — texto
- Série — texto
- Valor — reais positivos com até duas casas

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Nota recebida” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [M01](../../../../knowledge/fichas/M01.md) · [M02](../../../../knowledge/fichas/M02.md)
