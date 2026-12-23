# Revisão de controles • 15/12/2026

Perfil de consultoria para projetos Studio. Alvo de estudo Voyager 2.0.0. Nenhum acesso ao servidor. [Critérios e fontes por seção](../rag/fontes/Segurança%20Fluig.md).

## Evidências

A [matriz de arquivos e linhas](controles-fluig.csv) registra 8 sinais por projeto, 312 registros em 39 projetos. Busca textual reproduzível com python laboratorio/revisao_controles.py. Indica presença do padrão, sem certificar cobertura, execução ou ausência de falhas. Testes locais executados em piloto/dataset.test.js, piloto/teste.js e luna-38/teste.js sob eclipse-fluig. APIs de servidor simuladas.

## Prioridades para homologação

|Prioridade interna|Evidência local|O que confirmar e evidência esperada|
|---|---|---|
|Alta • acesso e segregação|[Férias, atribuições](../eclipse-fluig/piloto/projetos/Fluig_ferias/README.md) e [grupos propostos](../eclipse-fluig/luna-38/grupos.csv)|Determinar quem responde por cada unidade, hierarquia e substituição. Registrar teste com perfis distintos e permissão efetiva.|
|Alta • vínculo com RM|[Adaptador de Férias](../eclipse-fluig/piloto/projetos/Fluig_ferias/datasets/ds_Ferias_Vinculo.js), funções vinculosConfirmados e createDataset|O mapa inicia vazio. Confirmar origem autorizada, identidade do contexto, filtros e permissão do dataset de origem. Validar bloqueio de vínculo ausente e múltiplo.|
|Alta • integridade de decisões|[Cotação, validateForm](../eclipse-fluig/luna-38/projetos/Fluig_cotacao/forms/cotacao/events/validateForm.js) L46–98 e [Férias](../eclipse-fluig/piloto/projetos/Fluig_ferias/forms/ferias/events/validateForm.js) L42–88|Há conferência de decisões nos campos do formulário. A aprovação pelo próprio solicitante é recusada na simulação desde 23/12/2026 e depende de homologação no servidor. Verificar autoria, valor, etapa e versão contra dados persistidos sob controle do servidor. Conferir movimentação em bloco.|
|Média • saída de texto|[Cotação, customizado](../eclipse-fluig/luna-38/projetos/Fluig_cotacao/forms/cotacao/customizado.js) L16 e [displayFields](../eclipse-fluig/luna-38/projetos/Fluig_cotacao/forms/cotacao/events/displayFields.js) L11|O resumo usa textContent e o contexto injetado contém número e booleano. Manter texto livre fora de scripts. Revisar escape em cada destino adicional.|
|Alta antes de habilitar integrações|[Guia dos 38 projetos](../eclipse-fluig/luna-38/README.md), seção Antes da publicação|Verificar cadastro de serviços, credenciais, logs, TLS e conciliação ao implementar as operações externas.|

As prioridades representam verificações pendentes, sem demonstração de comprometimento. Registrar resultado por build com referência de teste, perfil, expectativa, resultado observado e responsável. Os testes de interface não substituem a autorização no ambiente de destino.
