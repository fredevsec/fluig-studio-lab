# Fase 5 • Privacidade e desenvolvimento seguro

## LGPD • finalidade, necessidade e hipótese legal

A [LGPD, artigos 5º, 6º, 7º e 11](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) orienta a identificação do dado, finalidade e hipótese de tratamento. Registrar finalidade por processo, justificar a necessidade de cada campo e separar dados sensíveis. Não assumir consentimento como resposta padrão. Exemplo de RH proposto para planejamento de ausência requer vínculo e período. Evitar informações médicas livres na justificativa. Se o processo exigir documento de saúde, avaliar base específica, acesso e retenção com o responsável de privacidade.

## LGPD • registro de operações, retenção e direitos

Usar [LGPD, artigos 15, 16, 18, 37 e 46](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm). O registro inicial em laboratorio/fases/privacidade.csv cobre os 39 projetos como proposta. Validar com o controlador a atribuição de papéis, fundamento, destinatários e prazo por finalidade. Não apagar automaticamente o histórico ao concluir o processo. Identificar hipóteses de conservação e tratar pedidos de acesso e correção com identidade verificada. Incluir exportações, cópias offline e índices de busca no inventário.

## ANPD • incidente com dados pessoais

Conforme a [ANPD, Comunicação de Incidente de Segurança](https://www.gov.br/anpd/pt-br/anpd/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis), quando houver risco ou dano relevante, a regra geral prevê comunicação pelo controlador à ANPD e aos titulares em três dias úteis. Confirmar marco de conhecimento, regimes especiais e prazos específicos com o encarregado. A equipe técnica deve escalar prontamente, conter o incidente, preservar evidências em local restrito e registrar dados afetados, impacto e medidas. Não enviar informações pessoais para o RAG geral. O procedimento interno não substitui avaliação jurídica.

## Segurança do código • segregação e mínimo privilégio

Checklist interno. Verificar no servidor empresa, responsável, etapa, conteúdo aprovado e permissão da operação. Para políticas com segregação, separar abertura e aprovação. Testar usuário sem vínculo, empresa diferente, decisão repetida e autorização revogada. Oculte campos apenas como recurso visual. Escapar dados no contexto de saída conforme [convenções oficiais de formulário](https://github.com/totvs/fluig-agent-skills/blob/d69068324882abd68c1e5377c4295e04a601d3e6/context/conventions-form.md#L416-L432). Conferir decisões também em movimentação em bloco.

## Logs mínimos e dados no RAG

Proposta de auditoria local. Registrar correlação opaca e código de resultado permitido, sem texto livre, token, XML, nome, chapa ou e-mail. Se for necessária autoria, manter trilha de acesso restrito com finalidade e retenção definidas. Em documentos de revisão, usar dados sintéticos. O escopo lógico do índice local não equivale a autorização para compartilhá-lo com clientes. Antes de distribuir, segregar armazenamento, restringir perfis e validar removendo a fonte e reconstruindo o índice.
