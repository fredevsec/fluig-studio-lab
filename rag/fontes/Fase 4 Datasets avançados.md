# Fase 4 • Datasets e integrações avançadas

## wsConsultaSQL • coligada da sentença versus filtro empresarial

A [TOTVS, método RealizarConsultaSQL](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56892376987283-Cross-Segmentos-Backoffice-RM-Integra%C3%A7%C3%A3o-WebServices-wsConsultaSQL) define codSentenca, codColigada, codSistema e parameters. A coligada informa onde a consulta está cadastrada. Um filtro empresarial é um parâmetro próprio da sentença. Parâmetros múltiplos usam ponto e vírgula. A aplicação deve escolher a sentença e resolver o escopo no servidor. Na ausência de retorno, distinguir cadastro inexistente, restrição de perfil e resultado vazio. Consultar o WSDL local para envelope e tipos.

## defineStructure, onSync e onMobileSync • dataset offline

A [TOTVS, configuração offline](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27662372543255-Fluig-Plataforma-DES-N%C3%A3o-%C3%A9-poss%C3%ADvel-transformar-um-Dataset-em-Offline) exige defineStructure e nomes em maiúsculas para addColumn, setKey e addIndex. Planejar carga inicial e alterações em onSync. Verificar onMobileSync na atualização de um conjunto offline existente. No ensaio local, aplicar novo lote por chave de empresa e código, ordenar por revisão, manter marca de exclusão e ignorar eventos antigos. Confirmar semântica de exclusão no build. Não habilitar cópia móvel de informações pessoais sem avaliar escopo, revogação e retenção.

## DatasetFactory • contrato local e paginação

Em laboratorio/fases/dataset.js, createDataset simula catálogo empresarial. O contexto simulado fornece a empresa e as permissões. Nomes dos filtros permitidos são CODIGO, APOS e LIMITE. A resposta projeta EMPRESA, CODIGO e DESCRICAO. O cursor é o último código em ordem estável dentro de uma empresa. Um resultado vazio difere de consulta recusada. O laboratório usa códigos textuais e limite máximo de 50. Para produção, confirmar ordenação, índices, autorização da fonte e custo. Não publicar o arquivo sem implementar o adaptador.

## Idempotência, timeout e conciliação de gravações

Proposta de projeto para ERP. Antes de enviar, registrar empresa, operação, solicitação e revisão em chave durável e única. Vincular o conteúdo aprovado à chave. Uma referência reutilizada com conteúdo diferente exige análise. Se o envio ficar sem confirmação, consultar o ERP pela referência. Se houver uma única correspondência consistente, guardar a chave retornada. Diante de ausência ou conflito, suspender reenvio automático. O exemplo laboratorio/fases/operacoes.js mantém estados apenas em memória. Não assegura exclusão mútua distribuída ou recuperação após reinício.

## Retorno de movimento e serviço RM

A [amostra oficial, tarefa 18](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/solicitacao-compra-rm/workflow/scripts/solicitacao_compra.servicetask18.js) é referência para MovMovimentoTBCData. Validar coligada e IDMOV com releitura. Confirmar operação, chave e XML de cada módulo. Em RH a [alteração de férias existentes](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56867607046547-RH-RM-FOP-Como-Alterar-dados-do-cadastro-de-f%C3%A9rias-via-WebService-utilizando-a-ferramenta-SoapUI) não comprova suporte à criação de um novo pedido.
