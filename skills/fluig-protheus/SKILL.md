---
name: fluig-protheus
description: "Integrar Fluig ao TOTVS Protheus, validar dicionário, escopo por filial, pedidos de compra e rateios em rotinas ou serviços disponíveis."
---

# Integração Protheus

## Determinar o contrato
Confirme release, módulo, empresa, filial, compartilhamento e customizações no dicionário do ambiente. Registre campos por alias lógico, tipo e tamanho. Para pedidos, verifique SC7, C7_NUM e o identificador do item. Preserve zeros. Teste o mesmo número entre filiais e múltiplos itens. Não deduza nome físico de tabela ou unicidade global.

## Pedido com rateio
Separe cabeçalho, itens e distribuição de cada item. Verifique unidade, precisão, total distribuído, arredondamento e centro de custo válido. Confira no contrato se a distribuição usa valor ou percentual. O [exemplo TOTVS de ExecAuto com rateio](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56863858941715-Cross-Segmento-Backoffice-Linha-Protheus-ADVPL-Inclusao-de-Pedido-de-compra-com-rateio-de-centro-de-custo-Execauto) é referência para a equipe Protheus. Confirme a rotina MATA120 e o serviço publicado antes de implementar a chamada no Fluig.

Entregue mapa de entrada, retorno, chave de conciliação e tratamento das rejeições. Em operação com resposta perdida consulte a referência externa antes de repetir. Valide retorno parcial e reconcilie item a item.
