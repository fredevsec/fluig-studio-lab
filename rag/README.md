# RAG Fluig

## Fase 1 • busca unificada

O teste compara os registros indexados com as fontes selecionadas no disco. Reindexe após mudanças. A busca omite registros da biblioteca marcados BLOCKED, REJECTED, PENDING e DUPLICATE. Eles continuam disponíveis no arquivo local para inventário. Referências sem status exigem conferência manual.

Na indexação das referências gerais, endereços de e-mail detectados são omitidos dos trechos. Os originais permanecem intactos. O modelo homologacao.csv entra por caso e deve permanecer em branco nos campos de evidência, responsável e build. Registre execuções em cópias restritas fora das pastas indexadas.

A busca principal inclui os resumos autorais de fluig-knowledge/indexes/source_index.jsonl e os projetos ativos de eclipse-fluig/piloto/projetos e eclipse-fluig/luna-38/projetos. Também inclui laboratorio/consultas_rm.sql. A seleção está em acervo.py. Não lê pacotes ZIP, arquivos binários, workspaces Eclipse nem código externo bruto da biblioteca. Os exemplos gerais devem continuar livres de dados reais. O filtro de padrões sensíveis é parcial. Mantenha configurações de clientes fora dessas pastas.

Para pesquisar, execute na raiz do projeto.

~~~powershell
./rag/fluig.ps1 "ds_Ferias_Vinculo vinculosConfirmados"
./rag/fluig.ps1 "wf_ferias exclusivegateway11 decisao_7"
./rag/fluig.ps1 "cotacao validateForm.js aprovar"
./rag/fluig.ps1 "R15 MovMovimentoTBCData"
~~~

As fichas incluem ID de origem, versão, licença, URL e situação quando disponíveis. Consulte a fonte original antes de afirmar compatibilidade. Os registros de código trazem projeto, revisão por hash do texto e localização. Os HTMLs fornecem os campos nomeados e os diagramas fornecem atividades, condições e destinos. A descrição vetorial é compacta e pode ser compartilhada por campos ou atividades do mesmo arquivo. A busca lexical usa o trecho recuperável completo. A lista limita a dois resultados por arquivo das coleções novas e remove trechos de código idênticos na mesma consulta.

O comando -Indexar relê as fontes e reconstrói a lista de registros. Vetores são reutilizados por escopo e texto de entrada do modelo. Em caso de divergência entre o índice da biblioteca e suas fichas, revise a geração da biblioteca antes de atualizar o RAG. Não há monitoramento automático. Consultas sobre configuração real de servidor e identificadores inexistentes têm filtros heurísticos. Uma lista vazia significa falta de evidência recuperada.

Validação de 15/12/2026 • 543 arquivos, 2.745 registros, 22 consultas de regressão. Dos 2.730 registros gerais, 246 são da base anterior, 822 da biblioteca e 1.662 da coleção de código. Há outros 15 registros restritos ao escopo do cliente. Uma segunda indexação sem alteração reaproveitou os 1.907 vetores distintos.

Neste projeto, peça ao Codex “Consulte o RAG do cliente e explique como retomar uma compra após falha no RM. Cite página e fonte.” O agente lê as orientações de AGENTS.md e redige a resposta com as evidências. A busca funciona localmente sem chamada de API. Ao usar o Codex os trechos recuperados entram no contexto da conversa. Para consultar sem compartilhar trechos com o agente use o PowerShell diretamente.

## Consultar a partir da raiz do projeto

```powershell
./rag/fluig.ps1 "Quais são os parâmetros de RealizarConsultaSQL?"
./rag/fluig.ps1 "Como evitar duplicar pedidos por fornecedor se o RM falhar?" -Escopo cliente -Limite 3
./rag/fluig.ps1 -Testar
```

O comando devolve evidências em JSON. Cada resultado contém origem, página ou seção, texto e escores. A similaridade e o BM25 servem para ordenar, sem indicar probabilidade de acerto. A resposta em linguagem natural é produzida pelo Codex no chat.

## Adicionar ou remover conhecimento

1. Para conhecimento comum use rag/fontes. Para material específico de um cliente use rag/cliente, que fica fora do Git. Adicione apenas arquivos aprovados para esse local. Formatos aceitos incluem PDF com texto, Markdown e TXT UTF-8. Digitalizações sem texto precisam de OCR antes da inclusão.
2. O índice inclui também os Markdown em skills/fluig-*/. O [Git Mantra](https://fluiggers.com.br/uploads/short-url/rrV7cW5OqaN6jmxAA7hOaxiAYPM.pdf) está em fontes. As notas TOTVS são sínteses com links de origem. Não há varredura de sites nem importação automática do conteúdo dos links.
3. Execute `./rag/fluig.ps1 -Indexar` após qualquer mudança. A reconstrução substitui o índice anterior ao concluir. Um arquivo removido continua consultável até a reconstrução. O PDF do Git Mantra não é redistribuído neste repositório. Baixe-o do link acima para rag/fontes/git-mantra.pdf.
4. Execute `./rag/fluig.ps1 -Testar`. Os testes de referência pressupõem os dois PDFs originais e as notas TOTVS.

## Ambiente deste computador

Python 3.13 no ambiente isolado %USERPROFILE%/AppData/Local/FluigRAG/venv. Dependências testadas em requirements.txt. O modelo intfloat/multilingual-e5-base já existia no cache Hugging Face deste perfil. A revisão está fixada em rag.py. Outra máquina precisa do mesmo snapshot e ambiente Python. A busca combina embeddings de 768 dimensões e BM25. Documentos extensos são separados por página ou seção em blocos de até 126 palavras com sobreposição.

O arquivo NPZ em %USERPROFILE%/AppData/Local/FluigRAG inclui texto e vetores dos dois escopos. A filtragem ocorre antes do ranqueamento. É uma separação lógica para uso individual. Qualquer pessoa com acesso ao arquivo pode ler ambos os escopos. Para compartilhar com clientes, use armazenamento e controle de acesso separados.
