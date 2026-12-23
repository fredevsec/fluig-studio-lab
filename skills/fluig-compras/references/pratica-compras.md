## O que a solicitação de compras oficial cobre

O [exemplo oficial](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56890530915603-Fluig-Plataforma-BPM-Exemplo-de-processo-de-cria%C3%A7%C3%A3o-de-solicita%C3%A7%C3%A3o-de-compra-no-RM) e o [projeto](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/solicitacao-compra-rm/) demonstram uma solicitação aprovada por grupo antes da integração assíncrona. Os IDs do exemplo são início 4, aprovação 5, serviço 18, erro anexado 19, tratamento 20, fim 9 e reprovação 13. O código de movimento 1.1.01 e a filial de destino 1 são valores da amostra. Confirme ambos no cliente. Não trate essa solicitação como pedido definitivo por fornecedor.

## Da cotação ao pedido

Antes da integração confirme etapa do movimento, fornecedor, impostos, condição, frete, moeda, rateio e vínculo com requisição de origem. Se houver conversão de movimento, confirme o serviço de geração do destino no RM. Criar um registro isolado pode deixar o saldo de origem aberto. Faça homologação com dois vencedores, um pedido confirmado e outro com retorno perdido. Confira os itens no RM antes de liberar PDFs. A chave de retomada identifica um grupo aprovado. Não inclua número da tentativa nessa chave.
