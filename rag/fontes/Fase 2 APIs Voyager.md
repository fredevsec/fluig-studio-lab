# Fase 2 • Catálogo de APIs do Fluig Voyager

Estudo de 15/12/2026. Versão alvo informada Voyager 2.0.0. Documentação de produto e ensaios locais. O Swagger e o WSDL do cliente ainda precisam ser conferidos.

## BPM • move, movementSequence e tarefa ativa

A [TOTVS, Movimentar tarefa, Solução](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56889280973715-Fluig-Plataforma-BPM-Movimentar-tarefa-via-API) aponta para /process-management/swagger-ui/#/Requests/move. O exemplo usa /process-management/api/v2/requests/{processInstanceId}/move. A instância identifica a solicitação. A sequência do movimento vem do histórico da atividade corrente. targetState indica a atividade de destino. Não deduzir a sequência de movimento do ID do bloco.

Proposta de homologação. Ler tarefa e responsável, conferir permissão e ramo ativo. Montar assignee, targetAssignee, movementSequence, targetState e formFields com campos permitidos. Manter asManager desativado no ensaio comum. Se a tarefa mudou, interromper, reler e solicitar nova decisão. Depois de perda de resposta, conferir histórico antes de repetir. Não chamar a rota durante a indexação.

## hAPI.setCardValue e beforeTaskSave

Em evento do processo, usar o nome persistido do campo e um valor no formato esperado. O exemplo da [TOTVS, setCardValue](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56890551806995-Fluig-Plataforma-BPM-Como-utilizar-a-hAPI-setCardValue) considera a atividade corrente em beforeTaskSave. Nos campos pai e filho, confirmar índice existente e identificador do item. Para o ensaio, remover a linha intermediária, atualizar a última e reler a solicitação. Distinguir hAPI no workflow, form nos eventos e DOM no navegador.

## REST autorizado • getAuthorizeClientService e Content-Type

A [TOTVS, erro de tipo de conteúdo](https://centraldeatendimento.totvs.com/hc/pt-br/articles/29032913824023-Fluig-Plataforma-DES-Como-Resolver-o-Erro-Cannot-handle-text-html-content-type-ao-Consumir-API-no-Fluig) documenta o cliente autorizado e a necessidade de definir o tipo de conteúdo. Para integrar, cadastrar serviço e credenciais no servidor. Conferir Content-Type do corpo enviado, tipo recebido e status HTTP. Uma página HTML de login não prova sucesso de uma operação JSON. Registrar somente identificador da chamada e categoria do erro. Em gravações, conciliar quando o resultado for incerto.

## Voyager 2.0 • OAuth signature_invalid e standalone.xml

O [aviso de versão da TOTVS](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56891566648979-Fluig-Plataforma-DES-Retorna-signature-invalid-em-aplica%C3%A7%C3%A3o-que-consome-API) delimita a aplicação do procedimento antigo. No Voyager 2.0 a configuração migrou para standalone.xml. Para diagnóstico, comparar URL externa, assinatura e transformação pelo proxy com o contrato do ambiente. Evitar copiar ajustes de domain.xml e host.xml para o novo servidor. Confirmar modalidade e equipe responsável antes de qualquer mudança.

## API de datasets legada e contrato atual

O [catálogo antigo de DatasetServiceRest](https://api.fluig.com/old/resource_DatasetServiceRest.html) mostra POST /ecm/dataset/datasets com nome, projeção e filtros. Tratar essa rota como referência histórica. Confirmar na [documentação da plataforma](https://api.fluig.com/) e no ambiente a rota pública instalada, autenticação, paginação e formato do retorno. No servidor de formulário, separar DatasetFactory de uma chamada REST externa. Ensaiar zero linhas, várias linhas e resposta indisponível.

## GED e colaboração • documentId e sociableObjectId

Para documento já publicado, a [TOTVS, multiplesPlaces, passos 1 a 4](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56892054938515-Fluig-Plataforma-DES-Como-realizar-uma-publica%C3%A7%C3%A3o-com-anexos-utilizando-a-nova-api-de-multiplesPlaces) exemplifica obter o ID pela pasta e consultar /api/public/social/community/document/{documentId} para obter sociableObjectId. São identificadores para contextos diferentes. Conferir público e permissão antes de publicar. Testar separadamente listagem, leitura do documento e autorização para compartilhar. O laboratório não publica conteúdo.
