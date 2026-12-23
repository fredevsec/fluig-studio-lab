# Exemplos fictícios para adaptar

## Inventário no README da raiz

| Componente | Fonte | Depende de | Consumido por | Ordem |
|---|---|---|---|---|
| dsProdutosDemo | datasets/dsProdutosDemo.js | Consulta parametrizada do ERP | frmCompraDemo | 1 |
| frmCompraDemo | forms/frmCompraDemo/ | dsProdutosDemo | wfCompraDemo | 2 |
| wfCompraDemo | workflow/ | frmCompraDemo e grupo de compras | Solicitantes | 3 |

## Comentário para um dataset

```js
/**
 * dsProdutosDemo — lista produtos de uma filial autorizada.
 * Constraints obrigatórias: COLIGADA e FILIAL (texto, igualdade).
 * Constraint opcional: CODIGO (texto, preserva zeros à esquerda).
 * Retorno: CODIGO e DESCRICAO (texto), uma linha por produto.
 * Ausência: zero linhas. Falha de serviço: erro tratado pelo consumidor.
 * Consumidor: campo produto de frmCompraDemo.
 */
```

Se o dataset não aceitar filtros, declare isso. Confirme tipos, ordem, limites e comportamento real antes de publicar o comentário.

## Revisão de uma mudança de coluna

Exemplo de entrega em etapas para trocar DESCRICAO por NOME sem interromper a versão anterior do formulário.

1. Confirmar se algum consumidor usa posição de coluna ou esquema fixo. Se necessário, publicar um dataset separado.
2. Disponibilizar o contrato novo preservando a leitura antiga. Conferir o mesmo produto pelos dois contratos.
3. Atualizar consumidores e reabrir uma solicitação antiga em homologação. Validar também nova solicitação, lista vazia e falha do serviço.
4. Retirar o contrato anterior só após confirmar migração dos consumidores e fim da necessidade de retorno. Registrar a revisão do Git e as versões publicadas por ambiente.
