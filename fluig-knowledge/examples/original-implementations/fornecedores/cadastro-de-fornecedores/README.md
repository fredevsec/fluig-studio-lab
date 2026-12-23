# Fornecedores • Cadastro de fornecedores

[Abrir simulação](../../index.html#fornecedores/cadastro-de-fornecedores) · [Contrato local](projeto.json)

Consolidar identificação do parceiro. Estimativa inicial de 5 a 10 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Fiscal → Contabilidade → Fornecedor cadastrado

## Entradas obrigatórias

- Código — texto
- Empresa — texto
- Categoria — texto

## Regras e aceite

Exigir todos os campos e respeitar a sequência de responsáveis. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Fornecedor cadastrado” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [C05](../../../../knowledge/fichas/C05.md)
