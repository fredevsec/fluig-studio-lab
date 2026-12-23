# Fase 3 • Dicionários de dados por operação

Mapa inicial de 15/12/2026 para conferência por módulo e release. Identificadores documentados são pistas de mapeamento. Chaves físicas completas, tabelas customizadas e exposição por serviço dependem do ambiente.

## RM • movimento, filial e sequência NSEQITMMOV

A [TOTVS, inclusão de movimento e item](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56893263497619-Cross-Segmentos-TOTVS-BackOffice-Linha-RM-TOTVS-Gest%C3%A3o-de-Estoque-Compras-e-Faturamento-MOV-F%C3%B3rmula-Visual-Atividades-de-Inclus%C3%A3o-de-Movimento) relaciona o cabeçalho TMOV a CODCOLIGADA, CODTMV, CODLOC e IDMOV. Em TITMMOV, comparar IDPRD e NSEQITMMOV. Não usar código de produto como chave de linha. Um produto pode se repetir. Ensaiar duas coligadas com o mesmo IDMOV e o mesmo produto em mais de uma sequência. Conferir precisão e unidade com o metadado da instalação antes de somar.

## Protheus • SC7, MATA120 e rateio por centro de custo

Na [inclusão de pedido com rateio](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56863858941715-Cross-Segmento-Backoffice-Linha-Protheus-ADVPL-Inclusao-de-Pedido-de-compra-com-rateio-de-centro-de-custo-Execauto), C7_NUM identifica o número do pedido e CH_CC aparece na distribuição de centro de custo. A [referência MATA120](https://centraldeatendimento.totvs.com/hc/es/articles/29369253864599-Cross-Segmentos-TOTVS-BackOffice-L%C3%ADnea-Protheus-MI-Compras-SIGACOM-Orden-de-compra-autom%C3%A1tica-MATA120-ExecAuto) distingue C7_FORNECE, C7_LOJA e C7_ITEMSC. Preservar códigos como texto. Conferir empresa e compartilhamento de filial no dicionário SX2 e campos em SX3. Não confundir item da solicitação com linha do pedido. Validar soma de rateios por linha. ExecAuto é referência ADVPL e não comprova um endpoint REST.

## Datasul • ped-venda, nr-pedido e cNrPedCli

A [mensagem 132 do MPD](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56866059354899-Cross-Segmentos-Linha-Datasul-MPD-Mensagem-132-Pedido-de-Venda-j%C3%A1-existe-com-Nr-Pedido) identifica nr-pedido como chave única na tabela ped-venda. O [guia PORTVEN 2.0](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56864723808531-Cross-Segmentos-Linha-Datasul-PORTVEN-Guia-de-Customiza%C3%A7%C3%A3o-do-Portal-de-Representantes-2-0) cita cNrPedCli como número informado pelo cliente e tt-ped-item como tabela temporária. Guardar a referência comercial e a chave interna separadamente. Se o cliente informar uma referência repetida, consultar o pedido efetivo antes de gravar. Não tratar a tabela temporária como persistência física.

## WinThor • divergência PCPEDC PCPEDI e rotina 2336

A [TOTVS, posição de pedido](https://centraldeatendimento.totvs.com/hc/pt-br/articles/360053322193-WINT-Como-ajustar-quando-na-rotina-2336-alguns-pedidos-est%C3%A3o-com-a-posi%C3%A7%C3%A3o-na-PCPEDC-diferente-da-PCPEDI) documenta divergência de posição entre PCPEDC e PCPEDI. Na leitura, comparar situação geral com itens e sinalizar divergência para análise. Não inferir expedição concluída só pela posição geral. Confirmar chave do pedido, sequência, filial e domínio das posições na versão instalada. A correção administrativa da rotina fica fora do dataset de consulta.

## Validação do dicionário • SQL Server, Oracle, PostgreSQL e MySQL

Para cada coluna, registrar origem, tipo nativo, nulabilidade, precisão, chave, relacionamento e alias exposto. Conferir tamanho de códigos e preservar zeros. Comparar pesquisa por acento e caixa, campos vazios e nulos, datas em virada de mês e arredondamento. Testar ordenação determinística antes de paginar. O arquivo laboratorio/fases/dicionario.csv distingue referência documentada e campo pendente. Os ensaios em SQLite usam esquema reduzido fictício e não certificam nenhum desses bancos.
