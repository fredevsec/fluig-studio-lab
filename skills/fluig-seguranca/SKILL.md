---
name: fluig-seguranca
description: "Revisar defensivamente código Fluig, autorização em datasets e eventos, exposição de anexos, credenciais e logs."
---

# Segurança de aplicações

## Revisão por operação
Siga uma operação do formulário até a persistência. Para ler, alterar, aprovar e baixar, identifique o ator autenticado, empresa, vínculo, recurso, ação e decisão aplicada no servidor. Confira o contexto disponível em cada evento e em chamadas de serviço. Diferencie usuário técnico, executor e solicitante original.

Em DatasetFactory, trate constraints como filtros. Limite o conjunto aos vínculos permitidos antes da paginação. Falta de identidade ou filtro obrigatório deve gerar resposta controlada. Em validateForm confira transição, autoria, revisão e valores persistidos. Campos ocultos e readonly servem à interface.

## Evidência de correção
Em simulação com dois perfis fictícios, confira leitura autorizada e negativa entre empresas, inclusive cache, exportação e anexos. Procure dados desnecessários no retorno, HTML e logs. Use saída de texto segura e credenciais em serviço restrito. Apresente cada achado com arquivo e linha, efeito, correção mínima e teste de regressão. Oculte valores sensíveis. Diferencie regra documentada e controle observado.

[OWASP • autorização por requisição](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
