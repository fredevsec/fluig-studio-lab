---
name: fluig-winthor
description: "Desenhar consultas e integrações Fluig com WinThor para pedidos, itens, filial, divergências de posição e acompanhamento logístico."
---

# Integração WinThor

## Contrato de consulta
Confirme versão, rotina, filial e origem autorizada. Valide no dicionário os relacionamentos entre PCPEDC e PCPEDI, chave do pedido, sequência de item e domínio das posições. Preserve o código original junto da descrição. Evite inferir identificadores de outras linhas TOTVS.

## Posição divergente
Compare cabeçalho e conjunto de itens no mesmo instante de referência. Mostre posições por item e destaque informação ausente, posição desconhecida ou divergência. Verifique cancelamento e atendimento parcial antes de resumir o pedido. Uma divergência não comprova expedição concluída. Releia se houver atualização concorrente.

Teste pedido sem itens visíveis, dois itens do mesmo produto, posições mistas e filial fora do escopo. Entregue dataset de leitura com chave, momento da consulta e motivo da pendência. Encaminhe ajustes administrativos ao responsável pelo ERP. A [referência TOTVS sobre a rotina 2336](https://centraldeatendimento.totvs.com/hc/pt-br/articles/360053322193-WINT-Como-ajustar-quando-na-rotina-2336-alguns-pedidos-est%C3%A3o-com-a-posi%C3%A7%C3%A3o-na-PCPEDC-diferente-da-PCPEDI) não autoriza alterar tabelas pelo formulário.
