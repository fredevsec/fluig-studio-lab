---
name: fluig-datasets
description: "Projetar datasets Fluig, DatasetFactory, constraints, cache, sincronização e consulta de dados para formulários."
---

# Datasets e sincronização

Comece pelo contrato de entrada e retorno. Liste nomes, tipo lógico, origem, obrigatoriedade, chave, limites, ordenação e política de atualização. Preserve chapa e códigos com zeros. Restrinja o escopo no servidor pelo usuário e vínculo autorizado. Uma constraint recebida do navegador é apenas filtro.

Em dataset avançado confira createDataset(fields, constraints, sortFields), monte colunas antes de linhas com DatasetBuilder e mantenha a ordem. No consumidor diferencie values no navegador de rowsCount e getValue no servidor conforme API utilizada. Não envie SQL por constraint. Aceite só filtros previstos e mapeie-os a parâmetros cadastrados. Não busque a base inteira quando faltar filtro obrigatório.

Para offline defina defineStructure e use nomes em maiúsculas em addColumn, setKey e addIndex. Confira callbacks exigidos na versão. Planeje carga inicial, delta, exclusão, falha parcial e retomada. Evite sincronizar dados de pessoas além do escopo permitido.

Teste ausência, vínculo duplo, resposta vazia, indisponibilidade e muitas linhas. Uma consulta vazia e um erro de serviço precisam de resultados distinguíveis.

Para consultas e zoom, consulte os [exemplos analisados](references/pratica-datasets.md). Confira a versão e os parâmetros do cliente antes de adaptar.

## Fontes para conferir a versão alvo

- [Não é possível transformar um Dataset em Offline](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27662372543255-Fluig-Plataforma-DES-N%C3%A3o-%C3%A9-poss%C3%ADvel-transformar-um-Dataset-em-Offline)
- [Erro "Possible SQL Injection" ao consultar dataset customizado](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27662284366999-Fluig-Plataforma-DES-Erro-Possible-SQL-Injection-ao-consultar-dataset-customizado)
- [wsConsultaSQL](https://centraldeatendimento.totvs.com/hc/pt-br/articles/360016515671-Cross-Segmentos-Backoffice-RM-Integra%C3%A7%C3%A3o-WebServices-wsConsultaSQL)
- https://github.com/fluig
