---
name: fluig-git
description: "Organizar versionamento e documentação de projetos TOTVS Fluig, revisar mudanças entre componentes, preparar entregas Git e mapear dependências de datasets."
---

# Versionamento de projetos Fluig

Identifique o projeto exportado, o repositório e a política de integração existente. Se a pasta contiver só materiais de estudo ou skills, separe esse acervo dos fontes implantáveis. Sem repositório entregue inventário ou plano conforme solicitado. Criar remoto, enviar código ou publicar no Fluig exige escopo correspondente.

## Inventário e documentação

Preserve o layout da ferramenta de origem. Procure datasets, events, forms, mechanisms, reports, wcm/layout, wcm/widget e workflow quando presentes. Registre ausências relevantes sem criar pastas vazias. Diferencie fonte local, dependência compartilhada e configuração que existe apenas no servidor.

- No README da raiz, mapeie componente, caminho, identificador publicado, consumidores, dependências e ordem de implantação. Separe versão do código de versão publicada no Fluig.
- No README do componente, registre finalidade, pré-requisitos, configuração por ambiente, instalação, exemplo de uso, testes, limitações e equipe responsável. Confira quais arquivos entram no pacote exportado.
- Para dataset JS isolado documente o contrato junto ao código. Use os [modelos de documentação](references/modelos.md). Se houver divergência entre comentário, implementação e consumidor, explicite as três evidências antes de mudar o contrato.

## Revisão e entrega

1. Confira branch atual, destino real da revisão, alterações locais e diferenças preparadas e não preparadas. Preserve trabalho alheio. Se não houver padrão, sugira branch curta por mudança e revisão antes de integrar.
2. Agrupe mudanças por comportamento verificável. Ao mudar coluna, tipo ou constraint, localize consumidores em JS, zoom, widgets e eventos. Sinalize consumidores externos desconhecidos. Para mudança incompatível planeje período de coexistência ou novo identificador.
3. Em conflito de diagrama, compare atividades, IDs, condições, atribuições e scripts das duas versões. Reabra o resultado no editor compatível quando disponível. Registre validação pendente quando não houver editor. Um merge textual limpo não comprova que o processo funciona.
4. Antes da entrega registre revisão de origem, dependências, sequência de publicação, teste com solicitação nova e em andamento e plano de retorno. Reverter o código não desfaz movimentos no ERP. Evite incluir dados pessoais, credenciais ou configurações locais.

Referência de equipe — [Git Mantra, pp. 31–40 e 42–49](https://fluiggers.com.br/uploads/short-url/rrV7cW5OqaN6jmxAA7hOaxiAYPM.pdf). A hospedagem, as branches pessoais e a sequência dev → master são exemplos daquela equipe. Aplique a política do projeto atual.
