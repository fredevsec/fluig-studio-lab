# Comercial • Garantias

[Abrir simulação](../../index.html#comercial/garantias) · [Contrato local](projeto.json)

Conferir elegibilidade de peça. Estimativa inicial de 6 a 12 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Técnico → Comercial → Garantia aceita

## Entradas obrigatórias

- Peça — texto
- Série — texto
- Ocorrência — data
- Validade — data

## Regras e aceite

Bloquear ocorrência após a validade. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Garantia aceita” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [C06](../../../../knowledge/fichas/C06.md)
