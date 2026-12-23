## Mapa de consultas por DataServer no RM

O [projeto oficial](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/solicitacao-compra-rm/datasets) consome readView via wsDataServer. Essa rota difere de executar uma sentença cadastrada com RealizarConsultaSQL. Os nomes abaixo pertencem à amostra. Conferir maiúsculas, contexto, retorno e perfil antes de implementar.

| Dataset | DataServer | Filtros lidos | Colunas |
|---|---|---|---|
| rm_consulta_coligada | GlbColigadaData | coligada | CODCOLIGADA, NOMEFANTASIA |
| rm_consulta_filial | CtbFilialData | coligada, NOME | CODFILIAL, NOME |
| rm_consulta_centro_de_custo | CtbCCustoData | coligada, NOME | CODCCUSTO, NOME |
| rm_consulta_estoque | EstLOCData | coligada, filial, NOME | CODLOC, NOME |
| rm_consulta_produto | EstPrdDataBR | coligada, DESCRICAO | IDPRD, CODIGOPRD, DESCRICAO, CODUNDCONTROLE |

## Zoom dependente e isolamento

Em [custom.js](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/solicitacao-compra-rm/forms/solicitacao_compra/custom.js) reloadZoomFilterValues filtra filial e centro pela coligada e local de estoque pela coligada mais filial. Ao trocar a seleção, limpe códigos, descrições e valores incompatíveis. Invalide respostas atrasadas. Revise os produtos da grade ao mudar o contexto. No servidor verifique vínculo e contexto, restrinja o conjunto, codifique filtros segundo o contrato e diferencie sem resultados de serviço indisponível. Não replique configurações de autenticação embutidas em exemplos.
