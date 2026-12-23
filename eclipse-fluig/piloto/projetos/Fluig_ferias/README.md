# Férias • RH

Alvo informado • Voyager 2.0.0. Processo wf_ferias. Formulário local ferias.

## Atribuições para conferir

- wf_ferias • Férias • grp_gestao_rh
- task7 • Avaliar cobertura • grp_rh_gestor
- task9 • Validar período • grp_rh_rh

A correção volta ao executor do início. A correção reenviada invalida as decisões anteriores. Confirmar histórico, grupo de gestores e acesso por unidade. Recusa cancela o fluxo.

## Ensaio em homologação

1. Confirme a versão do servidor e o plugin da estação. Abra workflow/diagrams/wf_ferias.process e confira os grupos acima. O grupo do gestor é uma fila compartilhada. Para encaminhar ao gestor individual, defina o vínculo hierárquico com o RH antes da liberação.
2. Confirme com dados fictícios o retorno e os filtros de ds_ERP_Vinculo_Exemplo. Exija CODCOLIGADA, CHAPA textual com zeros, FUNCIONARIO e FILIAL. O e-mail vem do usuário Fluig. O contrato de leitura real permanece sem homologação.
3. O adaptador datasets/ds_Ferias_Vinculo.js começa vazio. Na cópia de homologação, associe um usuário de teste à coligada e chapa de teste em vinculosConfirmados. Em produção substitua essa função por uma consulta autorizada no servidor. Não versionar dados pessoais. Publique o dataset com o código ds_Ferias_Vinculo antes de testar o processo. Sem vínculo único, o envio é bloqueado.
4. Selecione o formulário local ferias, confira expediente, volume, grupo gestor e destino. Exporte processo e formulário juntos em homologação. Verifique se o código já existe no destino antes de escolher criação ou nova versão.
5. Confirme com o RH a obrigatoriedade do substituto, saldo, regras de fracionamento, período aquisitivo, antecedência e calendário. A contagem exibida inclui as duas datas. O piloto não calcula direito a férias nem saldo.
6. Para automatizar o registro no RM, identificar a operação de inclusão de pedido versus alteração de férias existentes. Obter contrato e exemplo anonimizado, planejar conciliação por solicitação e vínculo e testar retorno incerto antes de habilitar gravação. Não há escrita no ERP nesta versão.

Abra a solicitação, salve rascunho, reabra e envie. Verifique cada etapa na ordem Avaliar cobertura → Validar período. Em cada análise tente devolver sem motivo e confirme o bloqueio. Devolva com motivo e confira o retorno. Teste recusa e aprovação final em solicitações separadas. Confira a persistência e os participantes na Central de Tarefas.

O processo cobre decisões humanas. O objetivo “Período registrado” não implica execução automática em sistemas externos.
