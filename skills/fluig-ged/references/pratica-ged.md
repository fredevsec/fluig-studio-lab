## Documentos como saída ou gatilho

O [cadastro de fornecedor](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/cadastro-fornecedor) publica anexos no GED por servicetask3 e prevê tratamento em task8. Esse exemplo não comprova gravação do fornecedor no ERP. Grave o vínculo de cada arquivo publicado, incluindo versão, para retomar apenas pendências.

No caminho inverso, [afterDocumentPublisher](https://git.fluig.com/projects/SAMPLES/repos/exemplos-avancados-de-processos/browse/publicacao-de-documento-iniciando-processo/events/afterDocumentPublisher.js) inicia o processo de ciência para uma pasta mapeada. Defina quais versões exigem nova ciência. Evite que anexos gerados pela própria solicitação realimentem o evento. Teste nova versão, repetição e documento fora da pasta.

## Falha de atualização de documento

Em [AtualizarDocumento](https://github.com/sergiomachadosilva/fluig-utils/tree/4e4174028f9461e898f1d96e6445c3133d577d37/projetos/AtualizarDocumento), o serviço ECMDocumentService aparece na tarefa 7. O evento anexado 8 conduz a tratamento 9 e retorna ao serviço. Compare a versão no GED antes de repetir uma atualização cujo retorno foi perdido.
