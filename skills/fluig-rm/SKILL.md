---
name: fluig-rm
description: "Implementar leitura via wsConsultaSQL e escrita via wsDataServer do RM para Fluig, incluindo produtos, funcionários e movimentos."
---

# Integração com TOTVS RM

Para leitura, valide o WSDL e a sentença cadastrada no RM. RealizarConsultaSQL recebe codSentenca, codColigada da sentença, codSistema e parameters. Separe parâmetros múltiplos com ponto e vírgula conforme o contrato. Diferencie coligada da sentença de filtro empresarial. Não assuma que zero autoriza todas. Confira perfil e permissão quando a sentença parecer inexistente. Registre aliases, tipos, formato decimal e cardinalidade. Mantenha conexão no servidor.

Para movimento, obtenha em homologação um exemplo autorizado e anonimizado com ReadRecord de MovMovimentoTBCData. A chave combina coligada e IDMOV. Confira contexto de usuário, sistema e coligada. Compare XML de referência, esquema e tipo de movimento real antes de mapear SaveRecord. Separe inclusão de alteração, inclusive IDs gerados, itens, rateios, campos complementares e regras fiscais. Produto tem serviço próprio. Não replique XML de movimento para outros cadastros.

Confira retorno funcional, chave e releitura. Falha após envio pode significar operação concluída. Registre referência externa pesquisável e reconcilie antes de repetir. Sem mecanismo confiável de consulta, encaminhe resultado incerto para conferência. Não use escrita SQL direta como atalho. Entregue mapeamento e simulação quando faltar ambiente.

Para operações do ERP, consulte os [exemplos analisados](references/pratica-rm.md). Confira a versão e os parâmetros do cliente antes de adaptar.

## Fontes para conferir a versão alvo

- [wsConsultaSQL](https://centraldeatendimento.totvs.com/hc/pt-br/articles/360016515671-Cross-Segmentos-Backoffice-RM-Integra%C3%A7%C3%A3o-WebServices-wsConsultaSQL)
- [Importação/Exportação de Movimento via Webservice](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56894104519443-Cross-Segmentos-TOTVS-BackOffice-Linha-RM-TOTVS-Gest%C3%A3o-de-Estoque-Compras-e-Faturamento-MAT-Importa%C3%A7%C3%A3o-Exporta%C3%A7%C3%A3o-de-Movimento-via-Webservice)
- [Importação de Produto via Webservice](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56857269754259-Cross-Segmentos-TOTVS-BackOffice-Linha-RM-TOTVS-Gest%C3%A3o-de-Estoque-Compras-e-Faturamento-PRD-Importa%C3%A7%C3%A3o-de-Produto-via-Webservice)
