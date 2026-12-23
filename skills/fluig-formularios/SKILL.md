---
name: fluig-formularios
description: "Criar e revisar HTML, JS, Style Guide, eventos de formulário, zoom e tabelas pai-filho no Fluig e My Fluig."
---

# Formulários e mobile

Identifique editor visual ou formulário codificado e preserve os identificadores persistidos. Construa a matriz campo × atividade × visibilidade × edição × obrigatoriedade × fonte. Em HTML mantenha name estável. Separe JS do navegador de scripts do servidor. Não dependa de DOM ou sintaxe moderna no servidor sem conferir runtime.

Em projetos clássicos, use displayFields para inicialização sem sobrescrever histórico, enableFields para edição por etapa e validateForm para regras de envio. Respeite rascunho e confira WKCompletTask e WKNumState no contexto real. Se usado, beforeSendValidate dá retorno imediato ao usuário. Revalide no servidor campos calculados e decisões. Não grave no ERP durante renderização.

Em pai-filho percorra índices existentes via form.getChildrenIndexes quando disponível, leia campo___índice e use chave de negócio própria. Ao copiar para subprocesso crie linhas de destino. Teste remover a linha do meio e reabrir. Ao trocar coligada descarte respostas de buscas anteriores e limpe zoom dependente.

Em My Fluig teste online, offline, reconexão e sincronização. Há restrição documentada de carregamento offline com versões em rascunho. Indique dado desatualizado e confirme no servidor antes da gravação.

Para eventos e itens, consulte os [exemplos analisados](references/pratica-formularios.md). Confira a versão e os parâmetros do cliente antes de adaptar.

## Fontes para conferir a versão alvo

- [Eventos de formulário](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56893175816851-Fluig-Plataforma-FORM-Eventos-de-formul%C3%A1rio)
- [Por que ocorre erro ao transferir dados entre formulários com pai x filho](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56891825537811-Fluig-Plataforma-FORM-Por-que-ocorre-erro-ao-transferir-dados-entre-formul%C3%A1rios-com-pai-x-filho)
- [Como tornar solicitação offline no My Fluig](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56890746517267-Fluig-Plataforma-MOB-Como-tornar-solicita%C3%A7%C3%A3o-offline-no-My-Fluig)
- https://style.fluig.com/
- https://academy.fluig.com/course/index.php?categoryid=7
