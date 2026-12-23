from fontes import *
import csv,io,collections
from projetos import projetos
stats=read('inventory/stats.json')
for k,t in zip(['X01','X02','X03'],['Compra Universo 2022','Processo ES6','Processo com IA']):
    ids[k]=('Fluig',t,read(f'inventory/log/{k}.json')['url'])
notas=dict(R01='Separação entre cliente e revisão Store em context/persona-routing.md.',R02='Coleção de amostras. Selecionar o subprojeto e verificar dependências.',R03='Cotação com convite por e-mail, aprovação e recebimento. Separar visibilidade das propostas e autorização de compra.',R04='Centro de custo Protheus e cadastro de produto RM. Validar empresa e filial.',R05='Treinamento de portais. Testar duas instâncias do mesmo componente.',R06='Cadastro de clientes Protheus e produto RM. Comparar o segundo diagrama com R04.',R07='Angular com PO UI. Conferir versões no manifesto.',R08='Início de processo por widget. Testar clique repetido.',R09='Força de vendas. Confirmar origem do preço.',R10='Fluxo de suporte. Medir tempo por etapa e definir reabertura.',R11='Avaliação de feedback em portal. Separar avaliação de publicação.',R12='Material didático com contratação e vendas.',R13='Conector MySQL legado. Excluir bibliotecas empacotadas de produtos novos.',R14='Treinamentos Analytics com GoodData. Confirmar disponibilidade do serviço.',R15='Cinco datasets de apoio e integração RM. A tarefa 18 usa MovMovimentoTBCData e SaveRecord. Interpretar coligada e IDMOV juntos. O evento 19 leva à tarefa 20. Conciliar antes de retornar ao serviço.',R16='Artigo de apoio ao R15.',R17='TarefaAquisicao encaminha por tipo de item. Validar caminho sem categoria correspondente.',R18='Protheus 11. Aprovar solicitação e pedido são fluxos distintos.',R19='CLI em Go. Revisar escopo de arquivos antes de usar.',R20='Extensão para VS Code. Comparar pastas com o Studio.',R21='Zoom. Testar limpeza da seleção após alterar filtro.',X01='Mesma estrutura de processo de R03.',X02='Exemplo ES6. Validar mecanismo e build.',X03='IA em processo. Confirmar recursos habilitados.',P01='Coletânea de 27 páginas. Localizar ACPL antes de atribuir métricas.',P02='Consulta indireta, p. 41 sobre vencimentos.',P03='Case na p. 1.',P04='Domínio expirado.',P05='Menção na p. 35.',P06='Compras e orçamento, p. 17. Menções nas pp. 55 e 73.',P07='Possível duplicata de P06.',C05='Arkema e análises fiscal e contábil. Vínculo adicional não confirmado.',C06='Página coletiva. Separar garantia de peças de outros relatos como avaliação com Datasul.',C07='Seção Sou Energy. Compras e contas a pagar com WinThor.',C08='Seção Rede Oba. RH e RM.',E01='SGEE e AGOS. Vínculo com Fluig não demonstrado.',E02='Planejamento na p. 21, evidência indireta.',E03='Edital, p. 19. Execução não comprovada.',E04='Portal genérico. Objeto pendente de confirmação.')
versions=dict(R01='2.0.0+ (orientações)',X03='2.0.0+ (Studio e plataforma)',R08='1.6.1 (histórico)',R09='1.6.1 (histórico)',R10='1.6.1 (histórico)')
def lines(rows):return '\n'.join(json.dumps(x,ensure_ascii=False) for x in rows)
buf=io.StringIO(newline='')
w=csv.writer(buf,lineterminator='\n')
w.writerow('id,category,title,author,company,source_url,final_url,source_type,accessed_at,publication_date,license,commit_or_version,local_path,sha256,size_bytes,status,notes'.split(','))
sources=[];log=[];counts=collections.Counter();objects=set();licenses=[];index=[]
def document(path,k,title,topic,body,rev='',lic='autoria local',refs=None):
    save(path,body)
    txt=(base/path).read_text(encoding='utf8').splitlines()
    starts=[i for i,s in enumerate(txt) if s.startswith('# ') or s.startswith('## ')]+[len(txt)]
    for start,end in zip(starts,starts[1:]):
        for i in range(start,end,15):
            index.append(dict(source_id=k,title=title,subject=topic,path=path,section=txt[start].strip('# '),lines=[i+1,min(i+15,end)],version=rev or 'não indicada',license=lic,refs=refs or [],text='\n'.join(txt[i:min(i+15,end)])))
for k,(org,title,url) in ids.items():
    alias='C06' if k in ['C07','C08'] else k
    info=read(f'inventory/log/{alias}.json')
    tech=k in stats
    typ={'R':'Referência técnica','D':'Descoberta','X':'Exemplo adicional','C':'Case','M':'Manual','P':'Publicação','E':'Contratação'}[k[0]]
    if tech:typ='Comunidade' if 'R17'<=k<='R21' else 'Treinamento' if k in 'R04 R05 R06 R11 R12 R14' else 'Material técnico oficial'
    state='DUPLICATE' if k=='X01' else 'ANALYZED' if tech else 'DOWNLOADED' if info.get('local') else 'REJECTED' if k=='P04' else info['state']
    counts[state]+=1
    lic='MIT' if k in ['R01','R17','R19','R20','R21'] else 'inconclusiva'
    licenses.append(f'|{k}|{lic}|[origem]({url})|')
    rev=info.get('rev','')
    date=stats.get(k,{}).get('date','') or ('2026-12-05' if k=='R16' else '')
    local=f'inventory/trees/{k}.jsonl' if tech else info.get('local','')
    digest,size=info.get('sha',''),info.get('size','')
    if local:
        b=(base/local).read_bytes()
        if not tech:assert sha(b)==digest
        digest,size=sha(b),len(b)
    note=notas.get(k,'Tema do catálogo. Validar a seção específica antes de definir requisitos.')
    who=org if not k.startswith('D') else 'não indicada'
    if k=='C05':who='Arkema'
    w.writerow([k,typ,title,who if tech else '',who if not tech else '',url,info.get('url',url), 'git-tree' if tech else 'pdf' if local else 'web','2026-12-14',date,lic,rev,local,digest,size,state,note])
    log.append(f"- {k} • "+' → '.join(dict.fromkeys(['PENDING',info['state']]+(['DOWNLOADED'] if tech else [])+[state]))+f" · [registro](log/{alias}.json) "+str(info.get('http',info.get('reason',''))))
    path=f'knowledge/fichas/{k}.md'
    if k not in ('X01','R16'):
        sources.append(dict(id=k,category=typ,title=title,source_ids={'R03':['R03','X01'],'R15':['R15','R16']}.get(k,[k]),status=state,path=path))
    s=[f'# {k} • {title}',f'{typ} · {who} · [Fonte]({url}) · [Coleta](../../inventory/log/{alias}.json)',f'Estado {state} · licença {lic} · revisão {date or "desconhecida"} · consulta em 14/12/2026','## Observado no material',note]
    if tech:
        st=stats[k]
        s+= [f'Revisão {rev}. [Árvore, tipos e hashes](../../{local}) com {st["files"]} entradas, {st["static"]} textos examinados e {st["packages"]} pacotes detectados. Versão Fluig {versions.get(k,"desconhecida")}.']
        rows=[json.loads(l) for l in (base/local).read_text(encoding='utf8').splitlines()]
        seen=set()
        for x in rows:
            if 'object' in x:
                if x['object'] not in objects:assert sha((base/x['object']).read_bytes())==x['sha256']
                objects.add(x['object'])
            if 'bpm' not in x or x['sha256'] in seen:continue
            seen.add(x['sha256'])
            a=x['bpm']
            s+=[f"## Fluxo {a['processo']}",f"Arquivo {x['path']} · formulário {a.get('formulario') or 'desconhecido'}. Ligação pontilhada indica evento anexado.",'~~~mermaid','flowchart TD']
            for block in a['blocos']:
                label=re.sub(r'[^\w .-]',' ',(block.get('name') or '').replace('>',' maior que ').replace('<',' menor que ').replace('=',' igual a ')+' '+block['classe']+' '+block.get('scriptFileName',''))
                s.append(f'  n{block["id"]}["{label}"]')
            s.extend(f'  n{i} --> n{j}' for i,j in a['transicoes'])
            s.extend(f'  n{i} -.-> n{j}' for i,j in a['eventos_anexados'])
            s+=['~~~']
        s+=['## Entradas e indícios por linha','Primeira ocorrência por símbolo. Campos e colunas são amostras de nomes literais. Menções não comprovam execução.']
        for x in rows:
            signals=', '.join(f'{a} L{b}' for a,b in x.get('signals',{}).items())
            fields=', '.join(x.get('fields',[])+x.get('columns',[]))
            if signals or fields or x['path'].endswith(('package.json','go.mod','pom.xml','README.md','LICENSE')):
                s.append('- '+chr(96)+x['path']+chr(96)+' '+(signals or 'L1')+(' · '+fields if fields else ''))
    else:
        s.append('Escopo indicado pelo catálogo. Não comprova implantação, código ou uso atual. '+('Consulta direta inconclusiva.' if state in ('PENDING','REJECTED','BLOCKED') else ''))
        if local:s.append(f'[Publicação local](../../{local})')
    links=[f"[{p['nome']}](../../examples/original-implementations/{p['id']}/README.md)" for p in projetos if k in p['fontes']]
    s+=['## Inferência','Possível aplicação para estudo em '+', '.join(links) if links else f'Investigar o tema “{title}” com a área responsável.','## Recomendação','Delimitar quem inicia e quem aceita o resultado. Testar devolução, falha parcial e reenvio com chave única. Registrar decisão e correlação sem dados pessoais.','## Não informado','Sem garantia de compatibilidade, dependências completas, permissões, concorrência, idempotência ou auditoria em uso. Confirmar regras e atores ausentes antes de implementar.']
    document(path,k,title,typ,'\n\n'.join(s).replace('\n\n  n','\n  n'),rev,lic)
save('inventory/manifest.csv',buf.getvalue())
save('inventory/projects.jsonl',lines(sources))
save('inventory/licenses.md','# Revisão de licenças\n\nMIT requer preservar avisos. Verificar dependências e arquivos internos separadamente. Licença inconclusiva limita o material a consulta local. Não redistribuir.\n\n|ID|Licença|Evidência|\n|---|---|---|\n'+'\n'.join(licenses))
save('inventory/acquisition_report.md','# Coleta de 14/12/2026\n\nTransições reconstruídas por resultado da coleta. Para git-tree o hash e o tamanho descrevem o inventário. A árvore identifica cada original por SHA-256 e, se retido, por object. Para web, o hash identifica a resposta quando disponível. Para PDF, identifica o arquivo. C06 a C08 compartilham uma página. X01 repete a estrutura de R03. R16 documenta R15. P07 permanece em aberto.\n\n'+'\n'.join(log))
skills=read('inventory/skills.json')
document('knowledge/platform/skills.md','R01','Revisão de skills','Plataforma','# Revisão estática das skills oficiais\n\nRevisão de estrutura e referências literais. Conferir context/persona-routing.md antes de escolher regras. Para cliente, priorizar convenções de formulário e processo. Para Store, verificar critérios de parceiro. Manter scripts desativados até revisar cada dependência, versão e efeito de escrita. Nenhuma skill externa foi habilitada.\n\n'+'\n'.join(f'- {n} L1–{l} • '+(', '.join(d) or 'sem caminho literal identificado') for n,l,d in skills),read('inventory/log/R01.json')['rev'],'MIT')

