# Especialista Fluig no Codex

Base inicial de 14/12/2026. Abra uma nova conversa no projeto e peça, por exemplo, “Use o agente fluig_especialista para revisar a integração de pedidos no RM. Simule dois fornecedores e falha parcial.” Para usar uma skill diretamente, digite $ e o nome dela. Se a lista ainda estiver desatualizada, reinicie o Codex.

## Atalhos

- [fluig-git](skills/fluig-git/SKILL.md) — Versionamento, documentação e revisão de entregas. Veja os [modelos](skills/fluig-git/references/modelos.md).

- [$fluig-versoes](skills/fluig-versoes/SKILL.md) — Verificar novidades, patches, migração para Voyager, IA e compatibilidade do TOTVS Fluig.
- [$fluig-bpm](skills/fluig-bpm/SKILL.md) — Modelar ou corrigir workflows Fluig, arquivos .process, hAPI, atribuições, alçadas e atividades de serviço.
- [$fluig-formularios](skills/fluig-formularios/SKILL.md) — Criar e revisar HTML, JS, Style Guide, eventos de formulário, zoom e tabelas pai-filho no Fluig e My Fluig.
- [$fluig-datasets](skills/fluig-datasets/SKILL.md) — Projetar datasets Fluig, DatasetFactory, constraints, cache, sincronização e consulta de dados para formulários.
- [$fluig-rm](skills/fluig-rm/SKILL.md) — Implementar leitura via wsConsultaSQL e escrita via wsDataServer do RM para Fluig, incluindo produtos, funcionários e movimentos.
- [$fluig-apis](skills/fluig-apis/SKILL.md) — Integrar Fluig por REST ou SOAP com sistemas externos, movimentar tarefas pela API e definir contratos com Protheus, Datasul ou middleware.
- [$fluig-compras](skills/fluig-compras/SKILL.md) — Projetar no Fluig solicitações, cotações, mapa comparativo, vencedores por item, alçadas e pedidos de compra no RM.
- [$fluig-wcm](skills/fluig-wcm/SKILL.md) — Criar páginas WCM, widgets Fluig, portais externos de fornecedores e experiências públicas de cotação.
- [$fluig-ged](skills/fluig-ged/SKILL.md) — Definir publicação, versionamento, aprovação, validade, Lista Mestra e anexos no ECM/GED do Fluig.
- [$fluig-identity](skills/fluig-identity/SKILL.md) — Mapear TOTVS Identity, SSO, grupos, papéis, usuários Fluig e vínculos de funcionários do RM.
- [$fluig-analytics](skills/fluig-analytics/SKILL.md) — Definir KPIs, SLA, painéis Analytics e monitoramento de processos, prazos e gargalos no Fluig.

## Exercícios de aceitação

| Pedido | Resultado a conferir |
|---|---|
| Criar férias com nome, chapa, e-mail e filial | Detecta falta de e-mail no exemplo, distingue vínculos e não grava no carregamento. |
| Criar cotação com fornecedores externos | Distingue página visível de permissão de gravação. Isola propostas por rodada. |
| Retomar após timeout do RM | Preserva pedidos confirmados e investiga gravação tardia antes de reenviar. |
| Revisar migração para Voyager | Identifica versão de origem e de destino e indica quais itens dependem de homologação. |

## Manutenção

Para revisar a base, peça “Use $fluig-versoes para verificar mudanças oficiais desde 14/12/2026 até hoje e atualizar as skills afetadas, com fontes e testes”. A consulta de fontes atuais é feita sob demanda. Os arquivos não se atualizam sozinhos.

A [trilha de desenvolvimento](https://academy.fluig.com/course/index.php?categoryid=7) reúne cursos de JavaScript, Style Guide, Eclipse, APIs, Analytics e instalação. O [curso 107](https://academy.fluig.com/theme/totvs_fluig_academy/landpage.php?course=107) apresenta o Fluig Express. Consulte a documentação específica antes de aplicar um exemplo de curso em produção.
