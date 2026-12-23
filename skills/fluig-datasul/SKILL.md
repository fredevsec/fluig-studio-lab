---
name: fluig-datasul
description: "Mapear integrações Fluig com TOTVS Datasul, especialmente pedidos de venda, referências do cliente, PORTVEN e erros de duplicidade."
---

# Integração Datasul

## Identificar o pedido
Confirme módulo, release, estabelecimento, canal e contrato de integração. Diferencie o número interno nr-pedido em ped-venda da referência informada pelo cliente. Confira o significado de cNrPedCli no layout utilizado. Preserve o conteúdo textual da referência. Não use o código da solicitação como número interno sem regra explícita do ERP.

## Conciliação
Na mensagem 132, consulte a chave interna e o histórico do envio antes de atribuir outro número. Compare emitente, estabelecimento, referência, itens, quantidades e revisão. Uma coincidência parcial exige análise. Separe rejeição de negócio, pedido já efetivado e resultado desconhecido.

Entregue mapa de identidade nos dois sentidos e simule dois clientes com a mesma referência, reenvio da mesma revisão e alteração de itens. Verifique campos obrigatórios pela versão da interface. Um exemplo de layout não define endpoint ativo.

[TOTVS • mensagem 132](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56866059354899-Cross-Segmentos-Linha-Datasul-MPD-Mensagem-132-Pedido-de-Venda-j%C3%A1-existe-com-Nr-Pedido) e [PORTVEN](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56864723808531-Cross-Segmentos-Linha-Datasul-PORTVEN-Guia-de-Customiza%C3%A7%C3%A3o-do-Portal-de-Representantes-2-0).
