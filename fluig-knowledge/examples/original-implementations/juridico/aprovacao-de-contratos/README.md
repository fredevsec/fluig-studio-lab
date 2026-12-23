# Jurídico • Aprovação de contratos

[Abrir simulação](../../index.html#juridico/aprovacao-de-contratos) · [Contrato local](projeto.json)

Formalizar aceite de minuta. Estimativa inicial de 6 a 12 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Jurídico → Diretoria → Minuta aprovada

## Entradas obrigatórias

- Contrato — texto
- Versão — inteiro positivo
- Objeto — texto
- Valor — reais positivos com até duas casas

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Minuta aprovada” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [C12](../../../../knowledge/fichas/C12.md) · [R12](../../../../knowledge/fichas/R12.md)
