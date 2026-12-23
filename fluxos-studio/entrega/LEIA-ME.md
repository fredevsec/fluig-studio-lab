# Fluxos Fluig para homologação

Abra index.html após extrair o pacote. Cada segmento contém projetos independentes com diagrama, formulário compactado e ficha. Os ZIPs por segmento repetem esses pares para facilitar o compartilhamento. O ZIP geral organiza arquivos para revisão local.

## Preparação no Studio

1. Use uma cópia de projeto de homologação. Extraia o ZIP individual em forms, preservando a pasta com o nome do formulário. Coloque o .process em workflow/diagrams. Atualize o projeto no editor.
2. Confira a versão do Studio e da plataforma, o desenho, a categoria, o volume, o expediente e o vínculo local. A estrutura .metadata foi adaptada com a lista de servidores vazia. Se o editor exigir, recrie os metadados locais e selecione o HTML principal.
3. Mapeie os grupos provisórios da ficha para os responsáveis reais. Confira o mecanismo solicitante_transferivel herdado do modelo ou configure o retorno ao solicitante disponível no ambiente. Defina os prazos por setor.
4. Em homologação teste rascunho, abertura, aprovação por etapa, devolução, correção e recusa. Confira as expressões hAPI, os IDs das atividades e os botões da versão alvo. Valide o histórico após a limpeza dos campos de decisão.
5. Os dados básicos do solicitante vêm do usuário Fluig. Campos específicos, incluindo chapa e filial, aguardam os contratos dos datasets. Os cálculos exibidos são auxiliares. Integrações ERP, publicação de documentos, provisionamento e demais efeitos externos dependem de implementação e homologação próprias.

## Decisões de modelagem

A correção reinicia a aprovação. A recusa termina com cancelamento. Cada análise tem três saídas. As rotas por complexidade da Infraestrutura foram substituídas pelas etapas dos 39 projetos. O formulário usa o estilo do modelo. Os responsáveis, condições e a política de devolução são propostas para revisão. A validação local cobre estrutura, referências gráficas, rotas e eventos simulados. Não houve importação no Studio nem publicação em servidor.
