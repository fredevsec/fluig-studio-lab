---
name: fluig-apis
description: "Integrar Fluig por REST ou SOAP com sistemas externos, movimentar tarefas pela API e definir contratos com Protheus, Datasul ou middleware."
---

# APIs e integrações

Identifique sistema de origem, dono do dado, chave externa, operação e momento de confirmação. Localize a API pública correspondente no catálogo e no Swagger ou WSDL da instalação. Distinga documentação Java de endpoint REST. Para Protheus e Datasul confirme módulo e contrato do ERP de destino, sem transpor chaves do RM.

Para mover solicitação verifique /process-management/swagger-ui/#/Requests/move e o caminho relativo /v2/requests/{processInstanceId}/move. Consulte processHistory e tarefa ativa para obter movementSequence correto. Mapeie assignee, targetState, targetAssignee, asManager e formFields segundo o contrato e a permissão efetiva. Evite assumir gestor ou repetir uma transição com sequência obsoleta.

Descreva payload fictício, resposta, paginação, timeout e tratamento de falha. Em conflito releia estado antes de decidir. Diferencie rejeição funcional e falha de transporte. Em integrações assíncronas defina correlação, confirmação, mensagens repetidas e fora de ordem. Teste com simulador antes de qualquer envio real.

## Fontes para conferir a versão alvo

- [Movimentar tarefa via API](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27662239111191-Fluig-Plataforma-BPM-Movimentar-tarefa-via-API)
- https://api.fluig.com/
- https://academy.fluig.com/course/index.php?categoryid=7
