---
name: fluig-compras
description: "Projetar no Fluig solicitações, cotações, mapa comparativo, vencedores por item, alçadas e pedidos de compra no RM."
---

# Portal de Compras

Separe solicitação, proposta por fornecedor e rodada, e política de alçadas versionada. Use chaves estáveis de item e proposta. Preserve histórico de negociação e fixe a versão considerada na decisão. Identifique se a digitação é interna ou externa.

Monte mapa por item com quantidade solicitada, ofertada e aprovada, unidade convertida, moeda, desconto, frete rateado, tributos considerados e prazo. Confirme critérios de rateio, arredondamento e desempate. Ausência de preço não vale zero. Separe ofertas incomparáveis. Confira somas por item e fornecedor em centavos e registre justificativas para exceções.

Confirme se a alçada usa total da solicitação ou outra base antes de dividir pedidos. Recalcule ao alterar quantidade, valor ou fornecedor conforme política. Registre decisão e justificativa. Agrupe por fornecedor e dados compatíveis de coligada, filial, moeda e condições.

Para cada grupo reserve uma chave única e persistente por solicitação, versão aprovada e grupo. Registre estado, referência enviada e retorno. Em concorrência use reserva atômica. Concilie envio incerto no RM. Reprocesse somente faltantes confirmados. Falha ao arquivar PDF não deve criar outro pedido.

Se a reserva expirar, assuma a conciliação por troca atômica do responsável com número de tentativa. Recuse confirmações locais de tentativas antigas e confira o resultado no ERP. Uma leitura vazia pode anteceder uma gravação tardia. Só reenvie após comprovar o encerramento sem gravação ou com garantia de deduplicação no destino usando a mesma chave. Se o serviço não oferecer essa garantia e persistir dúvida, suspenda para conferência manual.

Teste com A confirmado, B sem resposta e C ainda não enviado. Preserve A, concilie B e trate C uma vez.

Para solicitação e pedido, consulte os [exemplos analisados](references/pratica-compras.md). Confira a versão e os parâmetros do cliente antes de adaptar.

## Fontes para conferir a versão alvo

- [Importação/Exportação de Movimento via Webservice](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56894104519443-Cross-Segmentos-TOTVS-BackOffice-Linha-RM-TOTVS-Gest%C3%A3o-de-Estoque-Compras-e-Faturamento-MAT-Importa%C3%A7%C3%A3o-Exporta%C3%A7%C3%A3o-de-Movimento-via-Webservice)
- [wsConsultaSQL](https://centraldeatendimento.totvs.com/hc/pt-br/articles/360016515671-Cross-Segmentos-Backoffice-RM-Integra%C3%A7%C3%A3o-WebServices-wsConsultaSQL)

