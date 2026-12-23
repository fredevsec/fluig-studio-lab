# Logística • Transporte

[Abrir simulação](../../index.html#logistica/transporte) · [Contrato local](projeto.json)

Acompanhar entrega. Estimativa inicial de 6 a 12 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Transportadora → Recebedor → Entrega confirmada

## Entradas obrigatórias

- Carga — texto
- Origem — texto
- Destino — texto
- Previsão — data

## Regras e aceite

Origem e destino devem diferir. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Entrega confirmada” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [C03](../../../../knowledge/fichas/C03.md)
