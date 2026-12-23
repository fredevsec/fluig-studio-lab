## atendimento_chamados • versão do exemplo 1

Blocos observados no XMI. startevent4 (Início), task5 (Atender), task7 (Aprovar), endevent9 (Fim).

Transições. startevent4 → task5, task5 → task7, task7 → endevent9, task7 → endevent9.

Exemplo de estudo, sem homologação. [atendimento-chamados/workflow/diagrams/atendimento_chamados.process](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/atendimento-chamados/workflow/diagrams/atendimento_chamados.process?at=f5fa7e57025aa93f8662b922fe6fa02da5bc299d)

## pesquisa_satisfacao • versão do exemplo 1

Blocos observados no XMI. startevent1 (Início), usertask2 (Responder Pesquisa de Satisfação), endterminate3 (Fim).

Transições. startevent1 → usertask2, usertask2 → endterminate3.

Exemplo de estudo, sem homologação. [atendimento-chamados/workflow/diagrams/pesquisa_satisfacao.process](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/atendimento-chamados/workflow/diagrams/pesquisa_satisfacao.process?at=f5fa7e57025aa93f8662b922fe6fa02da5bc299d)

## atualizacao_pedido_venda • versão do exemplo 1

Blocos observados no XMI. startevent4 (Início), task5 (Aprovar alteração pedido), servicetask11 (Integração), endevent14 (Fim), endevent16 (Fim), task18 (Tratar situação), intermediateerror19 (Intermediário).

Transições. startevent4 → task5, servicetask11 → endevent16, intermediateerror19 → task18, task18 → servicetask11, task5 → servicetask11, task5 → endevent14, task5 → servicetask11.

Eventos anexados. servicetask11 → intermediateerror19.

Exemplo de estudo, sem homologação. [atualizacao-pedido-venda-protheus/workflow/diagrams/atualizacao_pedido_venda.process](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/atualizacao-pedido-venda-protheus/workflow/diagrams/atualizacao_pedido_venda.process?at=f5fa7e57025aa93f8662b922fe6fa02da5bc299d)

## cadastro_centro_custo • versão do exemplo 1

Blocos observados no XMI. startevent4 (Início), task5 (Cadastrar Centro de Custo), servicetask10 (Criar centro de custo), endcancel13 (Reprovar criação de centro de custo), endterminate14 (Criar centro de custo).

Transições. startevent4 → task5, task5 → endcancel13, task5 → servicetask10, servicetask10 → endterminate14.

Exemplo de estudo, sem homologação. [cadastro-centro-custos-rm/workflow/diagrams/cadastro_centro_custo.process](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/cadastro-centro-custos-rm/workflow/diagrams/cadastro_centro_custo.process?at=f5fa7e57025aa93f8662b922fe6fa02da5bc299d)

## cadastro_fornecedor • versão do exemplo 1

Blocos observados no XMI. startevent2 (Início), servicetask3 (Publicar documentos no GED), endevent5 (Fim - Fornecedor cadastrado), intermediateerror7 (Intermediário), task8 (Erro ao publicar documentos).

Transições. startevent2 → servicetask3, servicetask3 → endevent5, intermediateerror7 → task8, task8 → servicetask3.

Eventos anexados. servicetask3 → intermediateerror7.

Exemplo de estudo, sem homologação. [cadastro-fornecedor/workflow/diagrams/cadastro_fornecedor.process](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/cadastro-fornecedor/workflow/diagrams/cadastro_fornecedor.process?at=f5fa7e57025aa93f8662b922fe6fa02da5bc299d)

## integracao • versão do exemplo 1

Blocos observados no XMI. startevent4 (Início), endevent7 (Fim), servicetask8 (Integração).

Transições. startevent4 → servicetask8, servicetask8 → endevent7.

Exemplo de estudo, sem homologação. [integracao-servico/workflow/diagrams/integracao.process](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/integracao-servico/workflow/diagrams/integracao.process?at=f5fa7e57025aa93f8662b922fe6fa02da5bc299d)

## ciencia_publicacao_documento • versão do exemplo 1

Blocos observados no XMI. startevent4 (Início), task5 (Tomar Ciência), endevent9 (Fim).

Transições. startevent4 → task5, task5 → endevent9.

Exemplo de estudo, sem homologação. [publicacao-de-documento-iniciando-processo/workflow/diagrams/ciencia_publicacao_documento.process](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/publicacao-de-documento-iniciando-processo/workflow/diagrams/ciencia_publicacao_documento.process?at=f5fa7e57025aa93f8662b922fe6fa02da5bc299d)

## solicitacao_compra • versão do exemplo 1

Blocos observados no XMI. startevent4 (Início), task5 (Aprovação), endevent9 (Fim), endevent13 (Reprovado), servicetask18 (Integrar solicitação de compra), intermediateerror19 (Intermediário), task20 (Tratar situação).

Transições. startevent4 → task5, intermediateerror19 → task20, servicetask18 → endevent9, task20 → servicetask18, task5 → servicetask18, task5 → endevent13, task20 → endevent13.

Eventos anexados. servicetask18 → intermediateerror19.

Exemplo de estudo, sem homologação. [solicitacao-compra-rm/workflow/diagrams/solicitacao_compra.process](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/solicitacao-compra-rm/workflow/diagrams/solicitacao_compra.process?at=f5fa7e57025aa93f8662b922fe6fa02da5bc299d)

## Solicitacao_Site • versão do exemplo 1

Blocos observados no XMI. startevent5 (Início), inclusivegateway6 (Inclusivo), task8 (ANALISAR MELHORIA), task10 (IDENTIFICAR OPORTUNIDADE), task12 (TRATAR RECLAMAÇÃO), joingateway18 (Join), endevent22 (Fim).

Transições. inclusivegateway6 → task10, inclusivegateway6 → task12, inclusivegateway6 → task8, startevent5 → inclusivegateway6, task12 → joingateway18, joingateway18 → endevent22, task10 → joingateway18, task8 → joingateway18.

Exemplo de estudo, sem homologação. [Digital-Workplace-HEAD/DigitalWorkplace.zip!/DigitalWorkplace/workflow/diagrams/Solic_Site.process](https://github.com/fluig/Digital-Workplace/tree/47dd1864f3e25953c842bb446c7fcc9d337b5372)

## enviarEmailComAnexos • versão do exemplo 16

Blocos observados no XMI. startevent1 (Início), task2 (Aprovação), servicetask4 (Enviar e-mail), endterminate8 (Fim), intermediateerror9 (Intermediário), task10 (Tratar Erro).

Transições. startevent1 → task2, task2 → servicetask4, servicetask4 → endterminate8, intermediateerror9 → task10, task10 → servicetask4.

Eventos anexados. servicetask4 → intermediateerror9.

Exemplo de estudo, sem homologação. [fluig-datasets-HEAD/dsEnviarEmailComAnexos/processo-exemplo01/workflow/diagrams/enviarEmailComAnexos.process](https://github.com/sergiomachadosilva/fluig-datasets/tree/e652839a5bc1bc8bf24ca5b01d6cedff4f438b0d)

## enviarEmailComAnexos • versão do exemplo 32

Blocos observados no XMI. startevent1 (Início), task2 (Aprovação), servicetask4 (Enviar e-mail), endterminate8 (Fim), intermediateerror9 (Intermediário), task10 (Tratar Erro).

Transições. startevent1 → task2, task2 → servicetask4, servicetask4 → endterminate8, intermediateerror9 → task10, task10 → servicetask4.

Eventos anexados. servicetask4 → intermediateerror9.

Exemplo de estudo, sem homologação. [fluig-datasets-HEAD/dsEnviarEmailComAnexos/processo-exemplo02/workflow/diagrams/enviarEmailComAnexos.process](https://github.com/sergiomachadosilva/fluig-datasets/tree/e652839a5bc1bc8bf24ca5b01d6cedff4f438b0d)

## procAtualizarDocumento • versão do exemplo 17

Blocos observados no XMI. startevent4 (Início), servicetask7 (Atualizar Documento), intermediateerror8 (Intermediário), task9 (Tratar erro de integração), endterminate14 (Fim).

Transições. startevent4 → servicetask7, intermediateerror8 → task9, task9 → servicetask7, servicetask7 → endterminate14.

Eventos anexados. servicetask7 → intermediateerror8.

Exemplo de estudo, sem homologação. [fluig-utils-HEAD/projetos/AtualizarDocumento/workflow/diagrams/procAtualizarDocumento.process](https://github.com/sergiomachadosilva/fluig-utils/tree/4e4174028f9461e898f1d96e6445c3133d577d37)

## procAnexos • versão do exemplo 1

Blocos observados no XMI. startevent1 (Início), task2 (Aprovação), endevent4 (Fim).

Transições. startevent1 → task2, task2 → endevent4.

Exemplo de estudo, sem homologação. [fluig-utils-HEAD/projetos/ComponenteAnexos/workflow/diagrams/procAnexos.process](https://github.com/sergiomachadosilva/fluig-utils/tree/4e4174028f9461e898f1d96e6445c3133d577d37)

## ForcaVenda • versão do exemplo 2

Blocos observados no XMI. startevent1 (Início), task2 (Atividade), endevent4 (Fim).

Transições. startevent1 → task2, task2 → endevent4.

Exemplo de estudo, sem homologação. [ForcadeVendas-HEAD/workflow/diagrams/ForcaVenda.process](https://github.com/fluig/ForcadeVendas/tree/f4ba61582702651b7e7a4ffa3d47f0ffeab2ebbc)

## HELP_DESK • versão do exemplo 72

Blocos observados no XMI. startevent4 (Início), task5 (Analisar Ticket), task9 (Validar Solução), endevent12 (Fim).

Transições. startevent4 → task5, task5 → task9, task9 → task5, task9 → endevent12.

Exemplo de estudo, sem homologação. [HelpDesk-HEAD/workflow/diagrams/HELP_DESK.process](https://github.com/fluig/HelpDesk/tree/41e16b5a8f2af566d36be883a99b1c876d79c793)
