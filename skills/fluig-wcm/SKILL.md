---
name: fluig-wcm
description: "Criar páginas WCM, widgets Fluig, portais externos de fornecedores e experiências públicas de cotação."
---

# Portais e widgets

Separe visitante externo, colaborador e operador. Desenhe estados de carregamento, vazio, falha, enviado e encerrado. Em widget use identificador por instância e eventos restritos ao próprio contêiner. Confira dependências do Style Guide. Teste duas instâncias e renderização móvel.

Uma página pública pode abrir enquanto o REST do widget exige autenticação. A Central documenta essa situação com HTTP 403. Teste separadamente página, exibição do widget e operação permitida com dados fictícios. Verifique suporte no ambiente Cloud e configuração de publicação.

Para cotação externa compare WCM com página e serviço intermediário autorizado. Mantenha credenciais no servidor. Limite cada convite a fornecedor, solicitação, rodada e vigência. Confira escopo e estado no servidor inclusive para anexos. Registre a resposta uma vez, impeça alteração após fechamento e preserve rodadas anteriores. Separe salvar rascunho de confirmar proposta. Teste convite expirado, encerramento simultâneo e reenvio do mesmo formulário.

Para widgets e cadastros, consulte os [exemplos analisados](references/pratica-wcm.md). Confira a versão e os parâmetros do cliente antes de adaptar.

## Fontes para conferir a versão alvo

- [Página pública solicitando credenciais](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56867246067731-Fluig-Plataforma-WCM-P%C3%A1gina-p%C3%BAblica-solicitando-credenciais)
- [Erro 403 Forbiden é exibido ao consultar API Fluig em widgets de páginas públicas](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27662749435927-Fluig-Plataforma-WCM-Erro-403-Forbiden-%C3%A9-exibido-ao-consultar-API-Fluig-em-widgets-de-p%C3%A1ginas-p%C3%BAblicas)
- https://github.com/fluig
- https://style.fluig.com/
