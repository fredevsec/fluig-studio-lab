## Widget ausente e dados por instância

Se o componente foi implantado e não aparece para inclusão, confira application.uiwidget=true em application.info conforme [Central TOTVS](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56891185170195-Fluig-Plataforma-WCM-Widget-n%C3%A3o-%C3%A9-listado-para-ser-adicionado-em-uma-p%C3%A1gina). Nos [exemplos de binding e datasets](https://github.com/fluig/Widget-Eventos-Binding-e-Dataset/tree/076c6896ff74d566295eb0932a652a6074d319ad) o ZIP agrupa ds_Cars e widgets separados para eventos e dados. Teste duas instâncias com seletores locais e filtros diferentes. Distinguir ausência no catálogo de erro ao carregar dados.

## Cadastro com tabela filha

O [cadastro de pessoas](https://github.com/sergiomachadosilva/wgtCadastroPessoas/tree/d4990a765b7be666cdf6d9d8121223d2dafee973) separa templates de inclusão, consulta e alteração, scripts de modais, serviços e grid e dataset crud_cadastroPessoas01. Compare estado do modal com o registro persistido após reabrir. Para fornecedores, troque dados pessoais por exemplos fictícios e valide escopo no servidor. O [Digital Workplace](https://github.com/fluig/Digital-Workplace/tree/47dd1864f3e25953c842bb446c7fcc9d337b5372) inclui formulário, indicadores e Solic_Site.process no ZIP interno. Trate-o como exemplo legado.
