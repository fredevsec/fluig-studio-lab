# Cadastro de fornecedores • Fornecedores

Alvo informado • Voyager 2.0.0. Processo wf_cadastro_de_fornecedores. Formulário local cadastro_de_fornecedores.

## Atribuições para conferir

- wf_cadastro_de_fornecedores • Cadastro de fornecedores • grp_gestao_fornecedores
- task7 • Conferir empresa • grp_fornecedores_fiscal
- task9 • Validar categoria • grp_fornecedores_contabilidade

A correção volta ao executor do início. A correção reenviada invalida as decisões anteriores. Confirmar histórico, grupo de gestores e acesso por unidade. Recusa cancela o fluxo.

## Ensaio em homologação

Abra a solicitação, salve rascunho, reabra e envie. Verifique cada etapa na ordem Conferir empresa → Validar categoria. Em cada análise tente devolver sem motivo e confirme o bloqueio. Devolva com motivo e confira o retorno. Teste recusa e aprovação final em solicitações separadas. Confira a persistência e os participantes na Central de Tarefas.

O processo cobre decisões humanas. O objetivo “Fornecedor cadastrado” não implica execução automática em sistemas externos.

## Edição por etapa

Abertura e correção • Código, Empresa, Categoria.


Cada etapa decide e justifica. A correção preserva o motivo, limpa decisões e exige nova análise. Validar atribuições, prazos e permissões no servidor.
