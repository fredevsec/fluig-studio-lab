## Interpretar um diagrama .process do Studio

Em 15 exportações clássicas estudadas, a raiz XMI tem uma representação gráfica pi:Diagram e objetos BPMN irmãos. Localize BpmnProcess pelo tipo. Leia id, version e formSource. A versão no elemento gráfico pertence ao editor. Não confunda cardIndex com identificador do processo. Use sourceRef e targetRef nas SequenceFlow. Separe as anotações. No [Help Desk](https://github.com/fluig/HelpDesk/tree/41e16b5a8f2af566d36be883a99b1c876d79c793), a ligação de annotationtask7 ao início é visual. O caminho de negócio passa por análise e validação, com retorno para correção.

## Erro anexado à atividade de serviço

No [diagrama de compras](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/solicitacao-compra-rm/workflow/diagrams/solicitacao_compra.process), servicetask18 aponta para intermediateerror19 por attachedEvents. O evento aponta de volta por parentTask. Percorrer só SequenceFlow perde essa rota. A saída de erro leva a task20, que permite nova tentativa ou reprovação. Compare scriptFileName com workflow/scripts e a assinatura da função. Confira executionAttempts no editor, sem interpretar 0 como garantia de execução única. Trate timeout como resultado incerto.

## Escolher o evento que bloqueia a movimentação

A TOTVS documenta throw nos eventos de processo beforeTaskSave, beforeStateEntry e beforeCancelProcess. beforeStateLeave e afterProcessFinish são inadequados para impedir avanço por exceção. Separar regra de validação e efeito transacional. O histórico local não reverte o ERP. Para anexos compare o [exemplo beforeTaskSave](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/eventos/validacao_caracteres_anexo) com a regra de rascunho do cliente. Referências [exceções](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27662717491607-Fluig-Plataforma-BPM-Throw-n%C3%A3o-funciona-no-evento-de-processo-AfterProcessFinish) e [saída de estado](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27664913826839-Fluig-Plataforma-BPM-Tratamento-de-exce%C3%A7%C3%A3o-no-evento-beforeStateLeave).

## Solicitação vinculada e retorno

No exemplo [atendimento de chamados](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/atendimento-chamados/workflow/scripts), o atendimento e a pesquisa de satisfação têm diagramas separados. O atendimento publica anexos e dispara a pesquisa sem bloquear o encerramento. Defina correlação entre números, comportamento em reabertura e como detectar pesquisa já aberta. Para operações que exigem aguardar o filho, verifique o mecanismo de sincronização no editor antes de adotar esse padrão.
