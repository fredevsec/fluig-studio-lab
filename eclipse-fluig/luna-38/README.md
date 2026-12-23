# 38 projetos para o Eclipse Luna

Use Abrir-Projetos-Luna.cmd neste computador. Para outra estação, use File > Import > General > Existing Projects into Workspace e selecione Fluig-Luna-38.zip ou o ZIP de um segmento. Evite importar sobre projetos homônimos. O piloto de Férias fica no workspace próprio.

## Validação

O verificador em ../verificar/luna38.ps1 usa o Eclipse Luna e o modelo do Studio para abrir os XMI localmente. Rode com o workspace fechado. O comando node teste.js usa Chrome e Playwright para exercitar os formulários com dados sintéticos e APIs simuladas. Abra index.html para testar manualmente. Os simuladores não entram nos arquivos de publicação.

## Antes da publicação

- Use grupos.csv como inventário. Preencher a coluna de destino serve para documentar o mapeamento. Configure os grupos no editor, confira permissões e confirme se a atribuição por grupo atende à política de cada unidade.
- Confira expedientes, prazos, pasta de destino, versão, volume e formulário local. Valide o retorno ao executor inicial e a limpeza das decisões depois de cada correção.
- Autoaprovação: abra e aprove com o mesmo usuário e confirme a recusa. A regra lê requesterId no dataset workflowProcess e bloqueia a aprovação se não conseguir confirmar. Confira se requesterId usa o mesmo formato de WKUser e se o aprovador tem permissão para consultar esse dataset. O aceite final do solicitante em Gestão de chamados e Ordens de serviço é permitido.
- Campos bloqueados: na etapa de aprovação, reabilite um campo pelo navegador, altere o valor e envie. O valor gravado deve ser o original. Se todas as aprovações forem bloqueadas, confira primeiro o filtro workflowProcessPK.processInstanceId, porque a documentação consultada não lista filtro por instância, e se matSolicitante foi gravado na abertura. Confira também que a devolução limpa as decisões anteriores, porque a proteção de setEnabled com três parâmetros pode interferir em setValue conforme a versão.
- Os projetos cobrem fluxos humanos. Ações de ERP, publicação GED, widgets e integrações com serviços externos exigem implementação e homologação próprias. As regras de negócio e a distribuição de campos entre os responsáveis são propostas.
- No servidor de homologação, teste criação, rascunho, movimentação em bloco, devolução, reenvio, recusa e conclusão com usuários diferentes. Verifique a persistência dos dados e o histórico. Não há garantia de funcionamento pós-deploy a partir dos testes locais.
- O gerador usa os projetos anteriores e o CSS do piloto. Preserve alterações no Eclipse antes de qualquer regeneração com --regenerar.
