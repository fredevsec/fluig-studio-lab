# Dados ERP • 15/12/2026

## RM GDIC • dicionário de dados

A GDIC contém o dicionário do CorporeRM. Levantar módulo, release, tela, tabela, tipo, precisão, chave e relacionamento. Identificar campos complementares e cálculos antes de implementar consultas. [TOTVS, dicionário e modelo relacional](https://centraldeatendimento.totvs.com/hc/pt-br/articles/360059972013-Framework-Framework-RM-BD-Dicion%C3%A1rio-Dados-e-Modelo-Entidade-Relacional-de-Banco-de-Dados).

## RH RM PFUNC PPESSOA • vínculo e e-mail

O exemplo de chefia associa PFUNC.CODPESSOA a PPESSOA.CODIGO e obtém PPESSOA.EMAIL. Resolver coligada e chapa textual autorizadas antes da consulta. Preservar zeros. Um mesmo cadastro pessoal pode representar vínculos diferentes. E-mail do RM pode divergir do Fluig. Para chefia, conferir estrutura, substituição e vigência. [TOTVS, Meu RH, Chefe/Supervisor](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56864179063827-RH-RM-Meu-RH-Erro-ao-sugerir-F%C3%A9rias-n%C3%A3o-%C3%A9-poss%C3%ADvel-enviar-um-email-sem-que-o-endere%C3%A7o-seja-informado).

## Financeiro RM FLAN FCFO • cliente fornecedor compartilhado

Associar FLAN.CODCOLCFO a FCFO.CODCOLIGADA e FLAN.CODCFO a FCFO.CODCFO. Restringir FLAN.CODCOLIGADA separadamente. Um parceiro compartilhado pode ter coligada diferente da do lançamento. O exemplo trata valores em aberto. Confirmar direção, baixa parcial, status e moeda antes de adaptar a contas a pagar. [TOTVS, informações estratégicas, passo 1](https://centraldeatendimento.totvs.com/hc/pt-br/articles/360053371134-Cross-Segmentos-TOTVS-Aprova%C3%A7%C3%B5es-e-Atendimento-Atendimento-Como-retornar-dados-no-menu-informa%C3%A7%C3%B5es-estrat%C3%A9gicas).

## RM compras e vendas TMOV TITMMOV

TMOV é cabeçalho e TITMMOV contém itens. Confirmar coligada e IDMOV e preservar sequência de cada linha. Testar duas linhas do mesmo produto. Não somar o total do cabeçalho repetido após juntar itens. Conferir CODTMV e distinguir solicitação, pedido e faturamento. [TOTVS, geração de movimentos](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56863806334995-TOTVS-Educacional-Educacional-EDU-Tabelas-envolvidas-no-processo-de-gera%C3%A7%C3%A3o-de-movimentos-pelo-Educacional) e [exemplo oficial, tarefa 18](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/solicitacao-compra-rm/workflow/scripts/solicitacao_compra.servicetask18.js).

## RM wsConsultaSQL e DataServer

Resolver o escopo no servidor. RealizarConsultaSQL recebe codSentenca, codColigada, codSistema e parameters. Separar coligada da sentença da empresa consultada. Não enviar SQL pelo navegador. Validar aliases, permissão e quantidade de linhas. [TOTVS, wsConsultaSQL](https://centraldeatendimento.totvs.com/hc/pt-br/articles/360016515671-Cross-Segmentos-Backoffice-RM-Integra%C3%A7%C3%A3o-WebServices-wsConsultaSQL).

Para escrita, obter esquema de inclusão ou alteração e XML anonimizado. EstPrdDataBr é referência de produto e MovMovimentoTBCData de movimento. Guardar correlação, chave e resultado. Após timeout consultar referência antes de repetir. Sem resposta conclusiva encaminhar para conciliação. [TOTVS, produtos](https://centraldeatendimento.totvs.com/hc/pt-br/articles/4403960647575-Cross-Segmentos-TOTVS-BackOffice-Linha-RM-TOTVS-Gest%C3%A3o-de-Estoque-Compras-e-Faturamento-PRD-Importa%C3%A7%C3%A3o-de-Produto-via-Webservice).

## Protheus SX2 SX3 • tabelas e campos

Consultar a tabela lógica em SX2 e os campos em SX3. X3_ARQUIVO identifica a tabela do campo. Conferir tipo, precisão, validações locais e compartilhamento de filial. Evitar deduzir nome físico por concatenação. [TOTVS, campos SX3](https://centraldeatendimento.totvs.com/hc/es/articles/360025891993-Cross-Segmentos-TOTVS-BackOffice-L%C3%ADnea-Protheus-MI-Configurador-SIGACFG-Cuales-son-los-campos-de-la-tabla-SX3-del-diccionario-de-datos-en-Protheus).

## Protheus SA1 SA2 SB1 • clientes fornecedores produtos

Investigar SA1 para clientes, SA2 para fornecedores e SB1 para produtos. Proposta para parceiro recebe código e loja textuais e confere filial autorizada. Retornar chave, nome e situação. Para produto incluir unidade. Confirmar API e compartilhamento no ambiente. [TOTVS, cadastros](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56862746227091-RH-Linha-Protheus-MDT-Quais-as-tabelas-da-rotina-Funcion%C3%A1rios-X-Epi) e [Meu Protheus](https://centraldeatendimento.totvs.com/hc/es/articles/42471592297111-Cross-Segmentos-TOTVS-BackOffice-L%C3%ADnea-Protheus-MI-Compras-SIGACOM-Cu%C3%A1les-son-las-tablas-utilizadas-en-la-aplicaci%C3%B3n-Meu-Protheus).

## Datasul MFT • identificar tabela e campo

No Faturamento, posicionar o cursor no campo em edição e usar Ctrl + Alt + H. O exemplo indica natur.oper e perc-red-ipi. Variáveis temporárias e cálculos podem não revelar tabela. Não salvar alterações durante a identificação. Confirmar programa, estabelecimento e serviço. [TOTVS, MFT, solução](https://centraldeatendimento.totvs.com/hc/pt-br/articles/42776907218967-Cross-Segmentos-Linha-Datasul-MFT-Identificar-nome-de-tabelas-e-campos).

## WinThor PCFORNEC • rotina 202 e dicionário da 203

A rotina 202 cita PCFORNEC para fornecedores. Na 203 consultar Configurações e dicionário. Confirmar permissões, filial, chave e regras locais. Deixar a geração de código ao ERP. [TOTVS, rotina 202](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56865233093651-WINT-O-que-%C3%A9-necess%C3%A1rio-para-que-o-c%C3%B3digo-do-fornecedor-seja-gerado-automaticamente-durante-o-seu-cadastro-na-rotina-202) e [rotina 203, configurações](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56866232021779-WINT-Como-realizar-cadastro-na-rotina-203).

## SQL Server Oracle PostgreSQL MySQL • portabilidade

Roteiro de testes proposto. Para SQL Server conferir esquema e collation. Em Oracle revisar texto vazio, nulos e datas. Em PostgreSQL verificar esquema e caixa dos identificadores. Em MySQL validar modo SQL e agrupamento. Em todos testar precisão monetária, limites de datas, paginação ordenada e parâmetros tipados. Confirmar matriz de versões por ERP. A lista não comprova suporte dos quatro bancos em cada produto.

## Fluig • autopreenchimento em qualquer formulário

Padrão proposto. Inicializar na abertura. Resolver identidade no servidor e obter só atributos autorizados. Zero linhas indica ausência, uma permite preencher, múltiplas exigem seleção autorizada, falha deve preservar rascunho. Ao mudar filial limpar dependentes e descartar resposta antiga. Conferir chaves no envio e recalcular valores no servidor. Preservar o solicitante original nas aprovações. Em GED conferir acesso à revisão no download. Em dashboards aplicar escopo antes de agregar.
