# Logística • Expedição

[Abrir simulação](../../index.html#logistica/expedicao) · [Contrato local](projeto.json)

Agendar carregamento. Estimativa inicial de 6 a 12 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Separação → Conferência → Carga liberada

## Entradas obrigatórias

- Pedido — texto
- Doca — texto
- Volumes — inteiro positivo
- Data — data

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Carga liberada” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [C10](../../../../knowledge/fichas/C10.md) · [C03](../../../../knowledge/fichas/C03.md)
