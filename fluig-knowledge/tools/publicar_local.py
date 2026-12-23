"""Gera apenas arquivos locais."""
from entrega import *
guides="""architecture|Arquitetura e Studio|R01 R03 R15|Separe diagrama, formulário, eventos, datasets e serviços. Mapeie cada código de atividade ao script da mesma revisão. Uma mudança de nome no HTML exige revisão de leitura, validação e persistência.|Compare a tarefa 18 de R15 com o script associado e registre onde ocorre o efeito externo.
workflows|BPM e gateways|R03 R15 R17|Modele início, responsável, condição, destino e resultado por transição. Use rotas distintas para recusa e falha técnica. Em R15 a recusa encerra e o erro permite tratamento. Para cada gateway, documente o destino de ausência de decisão.|Trace o retorno da tarefa 20 e especifique como verificar se já existe movimento.
forms|Style Guide, Zoom e pai x filho|R01 R03 R21|Separe chave da descrição visível. Ao trocar a filial, limpar o produto dependente e reaplicar filtro. Para itens, usar índices existentes, sem presumir sequência após exclusão. Validar quantidade e preço no servidor e recalcular o total.|Remova o item intermediário e confirme que o último item participa da soma. Teste Zoom vazio e resultado múltiplo.
forms|Ciclo dos eventos|R01 R15 R17|Planeje displayFields para apresentação e enableFields para edição por etapa. Use validateForm para regras no servidor e beforeSendValidate para retorno imediato na interface. Diferencie rascunho de envio. Isole gravações externas em atividade própria.|Monte matriz por etapa com campos editáveis e obrigatórios. Devolva ao solicitante preservando os dados.
datasets|Contratos de dados|R04 R15|Para cada createDataset, defina nomes, tipos, paginação e filtros permitidos. Resolva o escopo pela identidade autorizada. Separe consulta vazia, resultado ambíguo e indisponibilidade. Não aceite SQL do navegador.|Simule zero, um e dois vínculos para o mesmo login. Exija escolha autorizada quando houver ambiguidade.
widgets|WCM, Angular e PO UI|R05 R07 R08|Isole seleção de elementos por instância. Separe carregamento, vazio e erro. Em Angular registre versões do pacote e dependências PO UI. No widget de início, bloquear novo envio até receber protocolo ou reconciliar a tentativa.|Renderize duas instâncias com filtros diferentes e teste atualização independente.
business-cases|ECM e GED|C02 C12 M01|Proposta de controle documental. Identifique pasta, classe, proprietário, revisão, validade e público. Exija aprovação da revisão específica e registre a substituição da anterior. Confirme permissões de leitura também nos anexos.|Simule a revisão 3 em análise com a 2 ainda vigente. Recuse a nova versão e confira a preservação da anterior.
integrations|RM, Protheus, Datasul e WinThor|R04 R15 R18 C06 C07|Em RM diferencie leitura e escrita de movimento. Confira coligada, filial, tipo de movimento e XML aceito na homologação. Em Protheus separe solicitação de pedido. Para Datasul e WinThor há referências de negócio, sem contrato de interface validado neste estudo.|Simule perda de resposta. Consulte a chave externa antes de reenviar e encaminhe resultado incerto para conciliação manual.
secure-development|Qualidade e observabilidade|R01 R15|Autorize por papel e unidade no servidor. Use identificador de correlação, duração e resultado sem payload pessoal. Defina limite de linhas, orçamento de tempo e caminho de falha. Proteja unicidade da operação com chave persistente.|Simule dois envios simultâneos e verifique um único efeito. Confira que o histórico registra a decisão e conserva sigilo.
platform|Laboratório e manutenção|R01 R12 X02 X03|Registre build, modalidade, Studio, ERP, runtime de cada script e dependências. Prepare dados fictícios, mapeie serviços de teste, versione artefatos juntos e planeje reversão. Antes de importar, revisar diferenças entre scripts de servidor e navegador.|Em ambiente autorizado, validar rascunho, envio, correção, falha, reprocessamento e migração de instâncias abertas. Esta biblioteca não publica artefatos.""".splitlines()
lista=[]
for i,line in enumerate(guides,1):
    area,title,refs,body,test=line.split('|')
    path=f'knowledge/{area}/{i:02}.md'
    links=' · '.join(f'[{k}](../fichas/{k}.md)' for k in refs.split())
    document(path,f'G{i:02}',title,area,f'# {title}\n\nRecomendações para projetos próprios com base em {links}\n\n{body}\n\n## Exercício de aceite\n\n{test}',refs=refs.split())
    lista.append(f'- [{title}](../{path}) • {refs}')
for p in projetos:
    path=f"examples/original-implementations/{p['id']}/README.md"
    document(path,p['id'],p['nome'],p['categoria'],(base/path).read_text(encoding='utf8'),refs=p['fontes'])
save('indexes/source_index.jsonl',lines(index))
coverage=f"""# Cobertura em 14/12/2026

69 registros originais e 3 adicionais. {len(set(x[2] for x in ids.values()))} URLs únicas, {len(list((base/'inventory/log').glob('*.json')))} tentativas ao todo, descontadas repetições internas. 23 recortes técnicos adquiridos, 22 conjuntos técnicos após agrupar R03 e X01. A unidade é o repositório ou recorte, inclusive ferramentas e treinamentos. Isso não mede a quantidade de implantações. Cinco PDFs baixados. {len(objects)} objetos textuais únicos conferidos por SHA-256.

{', '.join(f'{v} {k}' for k,v in counts.items())}.

67 registros com licença inconclusiva, incluindo páginas de referência. Cinco repositórios identificados como MIT. Conferir o [manifesto](../inventory/manifest.csv) antes de qualquer reutilização.

## Pendências de coleta

"""+'\n'.join(f"- {r['id']} • {r['status']} • [{r['title']}](../{r['path']})" for r in sources if r['status'] in ['BLOCKED','PENDING','REJECTED'])+'\n\n## Cobertura por tema\n\n'+'\n'.join(lista)+'\n\n## Protótipos por categoria\n\n'+'\n'.join(f'- {k} • {v}' for k,v in collections.Counter(p['categoria'] for p in projetos).items())
save('reports/coverage.md',coverage)
save('reports/compatibility.md','''# Compatibilidade a verificar

|Material|Indicação|Decisão para homologação|
|---|---|---|
|R01 e X03|2.0.0+|Confirmar build do Studio e da plataforma, permissões e recursos de IA.|
|R08 a R10|1.6.1|Tratar como referência histórica. Rever bibliotecas de interface e eventos.|
|X02 e R01|ES6 e convenções por ambiente|Verificar suporte de cada motor. Manter sintaxe conservadora em scripts Rhino sem confirmação.|
|R15 e R16|RM|Conferir contrato do DataServer, contexto, retorno, chave e política de nova tentativa.|
|R18|Protheus 11|Revalidar modelo e serviços na versão alvo.|
|Demais fontes|Indeterminada|Não presumir compatibilidade com Voyager.|

Nenhum pacote foi importado ou homologado. Consulte os caminhos e revisões em [manifesto](../inventory/manifest.csv).''')
save('reports/learning_report.md',f"""# Resultado das cinco fases

[Contagens, pendências e temas](coverage.md) · [Licenças](../inventory/licenses.md) · [Coleta](../inventory/acquisition_report.md)

A coleta e a análise estática permitiram comparar o [fluxo de cotação](../knowledge/fichas/R03.md), o [movimento RM](../knowledge/fichas/R15.md) e a [separação entre pedido e solicitação](../knowledge/fichas/R18.md). Em um projeto próprio, separar seleção de oferta, aprovação e integração permite recuperar uma falha de gravação sem pedir nova cotação.

## Currículo e base de consulta

{chr(10).join(lista)}

[23 skills oficiais e dependências identificadas](../knowledge/platform/skills.md). O índice tem {len(index)} blocos de fichas, guias e exemplos. O levantamento por símbolos é parcial. A revisão estrutural não certifica o comportamento das skills. A busca textual complementa o RAG existente e não treina o modelo.

## Portfólio

[39 protótipos e estimativas](product_backlog.md). Os cenários são autorais. Testes locais cobrem caminhos de decisão e apresentação. Confirmar requisitos com cada setor. Faltam autenticação, persistência, artefatos Studio, validações de servidor, contratos ERP e homologação. Sem execução de código coletado, instalação de skills externas ou acesso a produção.""")
for path in list((base/'knowledge').rglob('*.md'))+list((base/'examples').rglob('*.md'))+list((base/'reports').glob('*.md')):
    for link in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf8')):
        if not link.startswith('http'):assert (path.parent/link.split('#')[0]).exists(),(path,link)
print(coverage[:620],len(index))
