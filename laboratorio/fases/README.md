# RAG Fluig • fases 2 a 10

Verificação local em 15/12/2026. Os guias apontam para as fontes originais por assunto. Os exemplos usam dados fictícios.

| Fase | Material | O que falta confirmar em homologação |
|---|---|---|
| 2 | [APIs Voyager](../../rag/fontes/Fase%202%20APIs%20Voyager.md) e [simulador](operacoes.js) | Conferir build, autenticação, permissões e movimentação com usuário de teste. |
| 3 | [Dicionários ERP](../../rag/fontes/Fase%203%20Dicionários%20ERP.md) e [16 mapeamentos](dicionario.csv) | Comparar tipos e chaves com a versão e o módulo de cada cliente. Resolver pendências do WinThor antes de montar junções. |
| 4 | [Datasets avançados](../../rag/fontes/Fase%204%20Datasets%20avançados.md) e [dataset simulado](dataset.js) | Testar isolamento por empresa, paginação e sincronização. Após perda da resposta de gravação, conferir o registro no ERP antes de repetir. |
| 5 | [Privacidade](../../rag/fontes/Fase%205%20Privacidade.md) e [39 fichas](privacidade.csv) | Validar finalidade e participantes com cada área. Documentar agentes de tratamento, base legal, retenção, descarte e evidência de acesso permitido e negado. |

## Fases 6 a 10

| Guia | Ensaio local | Verificação no ambiente |
|---|---|---|
| [6 • BPM](../../rag/fontes/Fase%206%20BPM.md) | Alçadas cumulativas, devolução, junção paralela | B01–B05 |
| [7 • Formulários e mobile](../../rag/fontes/Fase%207%20Formulários%20e%20mobile.md) | Índices esparsos e respostas de zoom fora de ordem | F01–F04 |
| [8 • GED e acessos](../../rag/fontes/Fase%208%20GED%20e%20acessos.md) | Distribuição por empresa, versão e vigência | G01–G03 |
| [9 • Portais e indicadores](../../rag/fontes/Fase%209%20Portais%20e%20indicadores.md) | SLA sem duplicar solicitações por proposta ou pedido | W01–W03 |
| [10 • Testes e homologação](../../rag/fontes/Fase%2010%20Testes%20e%20homologação.md) | Testes de diagrama e roteiro de retorno | H01–H04 |

Os [cenários](cenarios.js) são exemplos para Node com entradas sintéticas. A [matriz de homologação](homologacao.csv) é um modelo indexado. Mantenha os resultados reais fora do acervo geral. Faça uma cópia por ambiente e registre build, responsável, resultado observado e referência à evidência restrita. Use aprovado, reprovado ou bloqueado após execução. Registre o motivo de qualquer caso não aplicável. Não altere o modelo com dados de clientes.

## Reproduzir na raiz do projeto

```powershell
node laboratorio/fases/teste.js
node laboratorio/fases/cenarios.test.js
python -B -X utf8 laboratorio/test_processo.py
python -B -X utf8 laboratorio/testar_dados.py
python -B -X utf8 laboratorio/fases/revisar.py
./rag/fluig.ps1 -Testar
```

O script revisar.py regenera privacidade.csv. Guarde decisões e evidências do cliente em arquivo separado e restrito. Se alterar fontes indexadas, execute `./rag/fluig.ps1 -Indexar` antes dos testes do RAG.

Os 67 casos de busca incluem as 52 verificações anteriores e 15 consultas de especialidades. Cada consulta nova deve retornar o SKILL.md correspondente entre os cinco primeiros resultados. Para conferir manualmente, rode `./rag/fluig.ps1 "Protheus SC7 pedido com rateio MATA120"`. Recuperar o guia não comprova sua ativação automática pelo Codex. Os testes com SQLite e JavaScript simulam comportamentos. A execução local não comprova compatibilidade com servidores, bancos dos fornecedores ou conformidade jurídica.

## Revisão de cobertura

Os casos A01, D01, D02 e P01 complementam as fases 2 a 5 na matriz de 23 casos. A fase 1 é testada pelo próprio RAG. O teste compara os registros do índice aos gerados pelas fontes selecionadas. Não verifica atualizações externas, disponibilidade de cada URL nem a correção de qualquer resposta gerada.

1. Antes de enviar Férias, validar o vínculo autorizado no [dataset do piloto](../../eclipse-fluig/piloto/projetos/Fluig_ferias/datasets/ds_Ferias_Vinculo.js). O mapa inicial está vazio. O [roteiro do piloto](../../eclipse-fluig/piloto/projetos/Fluig_ferias/README.md) usa e-mail do Fluig. Para obter e-mail do RM confirmar coluna e contrato. Definir operação de gravação e testar conciliação. A versão local não escreve férias no RM.
2. Antes da homologação confirmar build, plugin, papéis e regras por unidade. Definir limites mensuráveis para H04 e verificar recuperação após reinício com estado persistente. O conciliador local usa memória.
3. As 39 fichas de privacidade são propostas. Registrar decisões de tratamento, retenção e evidências em repositório restrito. A filtragem lógica do índice local não isola clientes que compartilhem acesso ao arquivo.
