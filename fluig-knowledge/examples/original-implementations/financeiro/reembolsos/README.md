# Financeiro • Reembolsos

[Abrir simulação](../../index.html#financeiro/reembolsos) · [Contrato local](projeto.json)

Conferir despesas individuais. Estimativa inicial de 5 a 10 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Gestor → Financeiro → Reembolso validado

## Entradas obrigatórias

- Despesa — texto
- Valor — reais positivos com até duas casas
- Comprovante — texto

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Reembolso validado” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [R12](../../../../knowledge/fichas/R12.md) · [M03](../../../../knowledge/fichas/M03.md)
