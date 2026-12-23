# Fornecedores • Avaliação

[Abrir simulação](../../index.html#fornecedores/avaliacao) · [Contrato local](projeto.json)

Registrar desempenho por entrega. Estimativa inicial de 6 a 12 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Recebimento → Qualidade → Avaliação publicada

## Entradas obrigatórias

- Fornecedor — texto
- Entrega — texto
- Nota — inteiro de 0 a 100
- Parecer — texto

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Avaliação publicada” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [C05](../../../../knowledge/fichas/C05.md) · [C09](../../../../knowledge/fichas/C09.md)
