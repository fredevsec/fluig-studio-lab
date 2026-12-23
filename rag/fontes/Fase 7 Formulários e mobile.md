## Matriz de edição e rascunho no formulário clássico
[TOTVS • Eventos de formulário, Dúvida](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56893175816851-Fluig-Plataforma-FORM-Eventos-de-formul%C3%A1rio) contextualiza scripts de formulário. Proposta de matriz por etapa para HTML e JS.
- Abertura. Servidor determina solicitante e empresa. displayFields preenche uma vez. O usuário informa itens. enableFields restringe edição.
- Correção. Preserve a identidade inicial, permita alterar itens e registre nova revisão. Não substitua o autor pelo executor atual.
- Aprovação. Itens ficam em leitura. Decisão é obrigatória ao concluir. Exija motivo na devolução.
- Envio. Em validateForm recalcule valores e confira o estado persistido, inclusive sem renderização prévia. Separe salvar rascunho de concluir. Valide evento e parâmetros no build alvo.

## Índices esparsos e zoom dependente
Prática local de pai-filho. Exclua a segunda de três linhas e reabra. Percorra form.getChildrenIndexes("itens") quando disponível e leia quantidade___1 e quantidade___3 pelos índices recebidos. Não renumere chaves de negócio. Verifique quantidade inteira positiva e preço em centavos no servidor. Recuse chave repetida ou total fora do intervalo seguro.
No zoom, trocas de filial A → B → A podem devolver a primeira resposta A por último. Incremente um contador a cada troca, limpe a seleção dependente e só aceite a resposta da geração atual. Reconfirme o vínculo no envio.

## My Fluig offline e reconexão
Em Processos, escolha o menu do processo e Tornar offline. Confira o indicador com data e hora. Há restrição de carregamento para formulários de processos com versões em rascunho. Veja [TOTVS • Solução e Atenção](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56890746517267-Fluig-Plataforma-MOB-Como-tornar-solicita%C3%A7%C3%A3o-offline-no-My-Fluig).
Roteiro proposto. Registre versão do app, sistema e build. Prepare online, desconecte, edite um item e altere a revisão no servidor de teste. Reconecte. Havendo conflito preserve a edição para revisão e solicite atualização. Simule nova tentativa sem duplicar o registro. Use um processo sem versão em rascunho como controle.
