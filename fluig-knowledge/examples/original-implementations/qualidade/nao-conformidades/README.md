# Qualidade • Não conformidades

[Abrir simulação](../../index.html#qualidade/nao-conformidades) · [Contrato local](projeto.json)

Tratar desvio e verificar eficácia. Estimativa inicial de 6 a 12 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Responsável → Qualidade → Desvio tratado

## Entradas obrigatórias

- Desvio — texto
- Causa — texto
- Ação corretiva — texto
- Prazo — data

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Desvio tratado” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [C09](../../../../knowledge/fichas/C09.md) · [R12](../../../../knowledge/fichas/R12.md)
