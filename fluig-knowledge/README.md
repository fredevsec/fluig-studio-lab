# Oficina Fluig

[Abrir os 39 protótipos](examples/original-implementations/index.html) · [Consultar o portfólio](reports/product_backlog.md) · [Ler o relatório das cinco fases](reports/learning_report.md)

Abra o HTML no Chrome. Selecione uma das 12 categorias e um projeto. Use os dados de exemplo ou outros valores fictícios. Envie, devolva com motivo, corrija e aprove. A simulação fica em memória e se perde ao recarregar ou mudar de projeto.

Em Compras, comece pela solicitação. Ao concluir, use o botão para continuar na cotação. O item e a quantidade seguem para a comparação de duas ofertas. Em caso de empate o encaminhamento fica suspenso. Quando há vencedor, o próximo botão leva item, fornecedor e total à aprovação. A escolha de RM ou Protheus simula o destino. Não há envio real nem vínculo persistente.

Cada pasta contém a ficha e o contrato JSON. O motor e a interface são compartilhados. Os protótipos de portais e integrações ilustram fluxos e saídas de negócio. Não incluem widgets WCM instaláveis, conectores ou pacotes de importação Studio.

## Consultar a base

Execute na pasta fluig-knowledge com Python 3 e Node disponíveis.

~~~powershell
python tools/busca.py RM SaveRecord
node examples/original-implementations/teste.js
~~~

O teste opcional de interface usa Chrome e Playwright já disponíveis na estação. Execute node tools/tela.js para testar em modo offline. Para alterar os campos edite tools/catalogo.txt e revise as regras em motor.js. O comando python tools/publicar_local.py recria relatórios, fichas, contratos, catálogo e índice a partir do inventário local. Salve adaptações antes de regenerar.

[Manifesto](inventory/manifest.csv) · [Licenças](inventory/licenses.md) · [Cobertura](reports/coverage.md) · [Compatibilidade](reports/compatibility.md)

Os arquivos em sources são referências de leitura. Mantenha essa pasta privada. Distribua apenas o trabalho próprio após revisão. O índice consulta fichas autorais e permanece separado do RAG geral.
