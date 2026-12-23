# Logística • Estoque

[Abrir simulação](../../index.html#logistica/estoque) · [Contrato local](projeto.json)

Controlar saída de material. Estimativa inicial de 6 a 12 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Almoxarife → Supervisor → Novo saldo

## Entradas obrigatórias

- Item — texto
- Armazém — texto
- Saldo — inteiro positivo
- Retirada — inteiro positivo

## Regras e aceite

Bloquear retirada acima do saldo. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Novo saldo” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [R04](../../../../knowledge/fichas/R04.md) · [C20](../../../../knowledge/fichas/C20.md)
