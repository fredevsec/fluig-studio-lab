# Financeiro • Prestação de contas

[Abrir simulação](../../index.html#financeiro/prestacao-de-contas) · [Contrato local](projeto.json)

Apurar saldo do adiantamento. Estimativa inicial de 5 a 10 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Gestor → Controladoria → Saldo para acerto

## Entradas obrigatórias

- Viagem — texto
- Adiantamento — reais positivos com até duas casas
- Gasto — reais positivos com até duas casas

## Regras e aceite

Subtrair o gasto do adiantamento, preservando sinal. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Saldo para acerto” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [M03](../../../../knowledge/fichas/M03.md) · [R12](../../../../knowledge/fichas/R12.md)
