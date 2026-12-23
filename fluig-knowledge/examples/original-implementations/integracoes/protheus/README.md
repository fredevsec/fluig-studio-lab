# Integrações • Protheus

[Abrir simulação](../../index.html#integracoes/protheus) · [Contrato local](projeto.json)

Consultar centro de custo. Estimativa inicial de 9 a 18 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Integração → Conferência → Centro de custo localizado

## Entradas obrigatórias

- Empresa — texto
- Filial — texto
- Centro de custo — texto

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Centro de custo localizado” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [R04](../../../../knowledge/fichas/R04.md) · [R18](../../../../knowledge/fichas/R18.md)
