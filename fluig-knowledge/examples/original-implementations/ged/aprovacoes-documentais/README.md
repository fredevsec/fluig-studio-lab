# GED • Aprovações documentais

[Abrir simulação](../../index.html#ged/aprovacoes-documentais) · [Contrato local](projeto.json)

Confirmar revisão para publicação. Estimativa inicial de 5 a 10 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Revisor → Publicador → Publicação autorizada

## Entradas obrigatórias

- Documento — texto
- Revisão — inteiro positivo
- Parecer — texto

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Publicação autorizada” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [C02](../../../../knowledge/fichas/C02.md)
