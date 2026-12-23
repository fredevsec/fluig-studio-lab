# Portais • Dashboards

[Abrir simulação](../../index.html#portais/dashboards) · [Contrato local](projeto.json)

Medir indicadores por período. Estimativa inicial de 10 a 20 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Analista → Gestor → Atingimento da meta

## Entradas obrigatórias

- Indicador — texto
- Período — texto
- Realizado — reais positivos com até duas casas
- Meta — reais positivos com até duas casas

## Regras e aceite

Dividir realizado pela meta positiva e apresentar percentual. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Atingimento da meta” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [R14](../../../../knowledge/fichas/R14.md)
