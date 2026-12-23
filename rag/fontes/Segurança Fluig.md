# Segurança de código no TOTVS Fluig

Estudo de 15/12/2026 para Voyager 2.0.0. Perfil de consultoria, pois são projetos Studio para clientes. A revisão documental usa a versão d690683 das orientações TOTVS. Confirmar o comportamento do build implantado. [Enquadramento por destino do componente](https://github.com/totvs/fluig-agent-skills/blob/d69068324882abd68c1e5377c4295e04a601d3e6/context/persona-routing.md#L15-L20).

## SQL Injection em dataset e constraint • comportamento da plataforma

O serviço bloqueia SELECT enviado por constraint nas atualizações indicadas pela [Central TOTVS, Solução](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56867199273747-Fluig-Plataforma-DES-Erro-Possible-SQL-Injection-ao-consultar-dataset-customizado). Manter o controle ativo. A proteção documentada cobre essa entrada específica.

Padrão interno para todo ERP. Receber somente filtros previstos, restringir tipo e tamanho e resolver empresa, usuário e filial no servidor. Usar consulta parametrizada com lista fixa de campos. Na falta de contexto obrigatório, interromper a leitura. Limitar linhas e colunas inclusive nas buscas Zoom. Confirmar permissões do dataset de origem separadamente das do adaptador. Não usar o parâmetro recebido do navegador como prova de autorização.

## Movimentação em bloco e validateForm • comportamento da plataforma

A movimentação em bloco executa validateForm sem chamar displayFields. [Central TOTVS, Solução](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27663240804887-Fluig-Plataforma-BPM-Comportamento-dos-eventos-validateForm-e-displayFields-em-movimenta%C3%A7%C3%A3o-em-bloco). No ensaio de homologação, processar casos autorizados com e sem abertura da tela e comparar decisão, motivo, autoria e dados persistidos.

## Autorização por etapa • orientação TOTVS e aplicação local

O navegador serve à interação. A decisão de acesso e as regras críticas pertencem ao servidor. [Convenções TOTVS, controle de acesso](https://github.com/totvs/fluig-agent-skills/blob/d69068324882abd68c1e5377c4295e04a601d3e6/context/conventions.md#L1949-L1964). Para os nossos formulários, usar enableFields para edição, beforeSendValidate para retorno imediato e validateForm para validar o envio. Um campo hidden, readonly ou disabled não comprova autoria. Conferir no servidor dados imutáveis e decisões anteriores com referência confiável. Para autorizações financeiras, registrar política, valor recalculado, ator e versão. Se a política exigir segregação, impedir autoaprovação e revisar substituições.

## XSS, WCMAPI.validateXSS e DOMPurify • orientação TOTVS para frontend

Exibir texto com textContent. A TOTVS orienta WCMAPI.validateXSS para sanitização de texto e DOMPurify.sanitize quando a interface aceita HTML. Evitar interpretar expressões dinâmicas. Aplicar escape adequado ao contexto de HTML, atributo e JavaScript. A exibição como texto em uma tela não cobre exportações, e-mails ou outros consumidores. [Convenções TOTVS, Segurança](https://github.com/totvs/fluig-agent-skills/blob/d69068324882abd68c1e5377c4295e04a601d3e6/context/conventions.md#L1894-L1947).

## displayFields e customHTML.append • orientação TOTVS para servidor

No Rhino, evitar interpolar texto livre em script. Restringir os valores encaminhados, serializar o contexto e aplicar escape para o ponto de inserção, inclusive delimitadores de script. A serialização JSON isolada não cobre toda inserção em HTML. DOMPurify pertence ao navegador. [Convenções de formulário, segurança por contexto](https://github.com/totvs/fluig-agent-skills/blob/d69068324882abd68c1e5377c4295e04a601d3e6/context/conventions-form.md#L416-L432).

## Serviços, HTTPS, credenciais e logs • integração

Para chamadas à plataforma no frontend, usar API pública documentada. Para terceiros autenticados, resolver credenciais no servidor com serviço configurado e escopo mínimo. [Convenções TOTVS, integrações](https://github.com/totvs/fluig-agent-skills/blob/d69068324882abd68c1e5377c4295e04a601d3e6/context/conventions.md#L2032-L2092). Recomendação interna para RM, Protheus, Datasul e WinThor. Manter HTTPS com certificados válidos. Registrar correlação, etapa, duração e código de resultado sem senha, token, XML completo ou dados pessoais. Separar erro funcional de indisponibilidade. Resultado incerto de gravação exige conciliação antes de reenvio.

## Fluig Store e App Review • critérios específicos de parceiros

Para produto distribuído pela Store, aplicar também a revisão de parceiro. Os critérios publicados tratam credenciais literais inclusive em comentários, tokens em armazenamento do navegador, parâmetros fixos de ambiente, TLS e acesso a serviços. Consultar [seção 2](https://github.com/totvs/fluig-agent-skills/blob/d69068324882abd68c1e5377c4295e04a601d3e6/context/partner-store-review-rules.md#L49-L69) e [seções 16 a 19](https://github.com/totvs/fluig-agent-skills/blob/d69068324882abd68c1e5377c4295e04a601d3e6/context/partner-store-review-rules.md#L416-L485). Uma revisão local não concede aprovação da Store. Para projetos de cliente, adotamos essas medidas preventivas como padrão interno e confirmamos exigências contratuais separadamente.

## Roteiro interno de segurança para homologação

1. Registrar build, revisão do código, ambiente, serviço de teste, perfil e resultado esperado. Usar dados fictícios e perfis de solicitante, aprovador e usuário de outra unidade.
2. Confirmar escopo de leitura, exportação, consulta pública, acesso a revisão e download de anexos. Testar papéis com e sem permissão em HML. Distinguir anexos do registro e da atividade conforme a [Central TOTVS](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56867178766355-Fluig-Plataforma-BPM-N%C3%A3o-%C3%A9-poss%C3%ADvel-visualizar-o-anexo-da-solicita%C3%A7%C3%A3o-utilizando-o-recurso-de-busca-do-Fluig).
3. Testar rascunho, aprovação, devolução, correção, cancelamento, movimentação em bloco e troca de responsável. Conferir autoria e histórico persistente do processo.
4. Testar vínculo vazio e múltiplo, mudança de filial, acentos e caracteres especiais. Confirmar que somente dados necessários chegam ao navegador e ao cache offline.
5. Simular timeout e retorno duplicado em serviço de teste. Reconciliar pela chave externa e documentar a recuperação. Conferir logs sem conteúdo sensível.
6. Registrar evidência sanitizada, responsável, data, resultado e decisão de liberação. Separar cada item em confirmado, pendente, reprovado ou não aplicável. Repetir após mudança de build, grupo ou contrato.
