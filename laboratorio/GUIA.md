# Laboratório Fluig e RM

Revisão de 14/12/2026. Para começar, leia a [solicitação de compras da TOTVS](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56890530915603) e compare o [código da amostra](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/solicitacao-compra-rm?at=f5fa7e57025aa93f8662b922fe6fa02da5bc299d) com o [contrato de consultas](../skills/fluig-datasets/references/pratica-datasets.md) e a [gravação](../skills/fluig-rm/references/pratica-rm.md).

## O que o exemplo resolve

```mermaid
flowchart LR
 A[4 Início] --> B[5 Aprovação]
 B --> C[18 Criar solicitação no RM]
 B --> D[13 Reprovado]
 C --> E[9 Fim]
 C -. erro anexado .-> F[19 Captura]
 F --> G[20 Tratar situação]
 G --> C
 G --> D
```

A aprovação é por grupo. O exemplo grava uma solicitação. O pedido por fornecedor exige definir o tipo de movimento e como consumir o saldo da requisição de origem. Antes de repetir a tarefa 18 é preciso saber se o RM gravou o registro. A linha pontilhada representa um evento anexado à tarefa.

| Passo | Evidência no exemplo | Verificação antes de publicar |
|---|---|---|
| Dados iniciais | displayFields, enableFields e afterProcessCreate | Reabrir rascunho e preservar solicitante ao trocar de executor |
| Pesquisas | Cinco datasets com readView | Alternar coligada e filial e verificar se estoque e itens continuam permitidos |
| Itens | tabela_itens, modal e datatable | Excluir linha central, ordenar e conferir produto, unidade e quantidade |
| Envio | validateForm e estados da amostra | Movimentar em bloco sem depender de displayFields |
| Integração | MovMovimentoTBCData e retorno composto | Conferir coligada e IDMOV, reler movimento e validar linhas |
| Recuperação | Evento 19 e tarefa 20 | Simular perda de resposta, reconciliar e evitar duplicidade |

## Evidências e reprodução

O [inventário](inventario.json) registra a revisão de origem, versão do processo, nós, transições, eventos anexados, scripts de serviço e alertas. A [síntese por diagrama](../rag/fontes/Diagramas%20Fluig%20analisados.md) está no RAG. São 15 diagramas com 14 identificadores distintos. O exemplo de e-mail com anexos aparece em duas versões. Foram descontadas as cópias internas do Help Desk e Força de Vendas. As 62 transições são registros SequenceFlow sem anotações, inclusive quando os destinos se repetem. Não foram avaliadas expressões de condição.

Os [exemplos avançados da TOTVS](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/) contribuíram com 118 arquivos de estudo e oito diagramas. Sete pacotes foram consultados no GitHub, com sete diagramas adicionais e exemplos de [widgets](../skills/fluig-wcm/references/pratica-wcm.md). Foram indexadas sínteses com referências e as 54 entradas do catálogo. O código de terceiros não foi executado nem copiado integralmente para o índice. A consulta ao catálogo localiza a referência, sem comprovar compatibilidade ou direito de reutilização.

A partir da raiz do projeto, execute em PowerShell:

```powershell
$python = "$HOME/AppData/Local/FluigRAG/venv/Scripts/python.exe"
& $python -B laboratorio/test_processo.py
node --test laboratorio/compras.test.js
./rag/fluig.ps1 -Testar
./rag/fluig.ps1 "Quais colunas o rm_consulta_produto devolve?"
```

Para analisar outro projeto, passe o caminho de um arquivo .process ou ZIP como argumento a laboratorio/processo.py. O leitor aceita XMI clássico e verifica até um nível interno de ZIP. Se receber apenas o diagrama sem a pasta scripts, não confere a existência dos scripts. Um relatório sem alertas não comprova importação. Abra a exportação no Studio e revise regras, raias e atribuições.

## Limite da simulação

[compras.js](compras.js) contém funções locais para testar regras com dados fictícios. Os IDs de início seguem a amostra. O modelo aceita quantidades decimais positivas sem separador de milhar. A precisão deve ser definida por unidade no cliente. A função de retomada decide a próxima ação e não implementa reserva em banco, persistência ou concorrência real. Não há conexão ao ERP.

## Homologação pendente

1. Identificar versão/build, editor, versão do RM, módulo, coligada e ambiente de testes. Conferir associações do formulário, expediente, grupos, serviços e publicação conforme [roteiro de versão](../skills/fluig-versoes/references/pratica-versoes.md).
2. Obter o modelo de leitura anonimizado de uma solicitação e de um pedido do tipo correto. Verificar campos complementares, origem e destino, produto, fornecedor, saldo, moeda, rateios e regra de arredondamento. Não transportar usuário, senha, endereço ou parâmetros fixos do exemplo.
3. Fazer um teste autorizado com dois fornecedores, rejeição, falha parcial e confirmação tardia. Conferir saldos e vínculos no RM. Se o retorno for inconclusivo, suspender o reenvio.
4. Conferir o acesso externo em cada etapa e a [publicação no GED](../skills/fluig-ged/references/pratica-ged.md). Validar casos antigos e novos e registrar as versões efetivamente publicadas. O retorno de versão do Fluig não desfaz operações já efetivadas no RM.
