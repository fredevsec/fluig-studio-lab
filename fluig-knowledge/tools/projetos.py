from fontes import *
import unicodedata
def slug(s):
    return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
root='examples/original-implementations/'
projetos=[]
backlog=['# Portfólio de produto','As fichas detalham escopo e aceite. Estimativas em dias de uma pessoa para um MVP isolado com simulação, sem homologação. Somente protótipos locais foram implementados.']
for line in (base/'tools/catalogo.txt').read_text(encoding='utf8').splitlines():
    if '|' not in line:
        cat=line
        continue
    nome,prob,fields,atores,out,refs=line.split('|')
    key=slug(cat)+'/'+slug(nome)
    roles=atores.split('>')
    fs=[]
    data={}
    if nome=='Férias':fields='Nome,Chapa,E-mail,Filial,'+fields
    for i,f in enumerate(fields.split(',')):
        n,_,opts=f.partition(':')
        m=n[-1] if n[-1] in '$#%@' else ''
        n=n.rstrip('@%#$')
        t='date' if m=='@' else 'number' if m else 'text'
        fs.append(dict(nome=n,tipo=t,marca=m,opcoes=opts.split('/') if opts else None))
        data[n]={'Nome':'Pessoa Exemplo','Chapa':'0007','E-mail':'teste@example.invalid','Filial':'F01','Saldo':'30','Meta':'200','Adiantamento':'250','Validade':'2027-12-31'}.get(n,opts.split('/')[0] if opts else {'date':'2027-02-0'+str(i+1),'number':str((i+1)*2),'text':n+' DEMO-'+str(i+1)}[t])
    p=dict(id=key,nome=nome,categoria=cat,problema=prob,campos=fs,papeis=roles,saida=out,fontes=refs.split(),exemplo=data)
    projetos.append(p)
    save(root+key+'/projeto.json',p)
    links=' · '.join(f'[{k}](../../../../knowledge/fichas/{k}.md)' for k in refs.split())
    dias=len(roles)+len(fs)+(4 if cat in ['Portais','Integrações'] else 0)
    regra={'Cotação':'Exigir parceiros distintos. Comparar preço unitário vezes quantidade, sem frete ou tributos. Mostrar empate sem escolher vencedor.','Estoque':'Bloquear retirada acima do saldo.','Homologação':'Bloquear documento vencido na data da análise.','Garantias':'Bloquear ocorrência após a validade.','Prestação de contas':'Subtrair o gasto do adiantamento, preservando sinal.','Transporte':'Origem e destino devem diferir.','Férias':'Usar dados sintéticos pré-carregados e validar ordem das datas. Em produção resolver vínculo no servidor.','Gestão de contratos':'O fim deve ser igual ou posterior ao início.','Aprovação de compras':'Simular escolha RM ou Protheus sem enviar movimento.','Pedidos':'Multiplicar quantidade pelo preço unitário.','Dashboards':'Dividir realizado pela meta positiva e apresentar percentual.'}.get(nome,'Exigir todos os campos e respeitar a sequência de responsáveis.')
    save(root+key+'/README.md',f"""# {cat} • {nome}

[Abrir simulação](../../index.html#{key}) · [Contrato local](projeto.json)

{prob}. Estimativa inicial de {dias} a {dias*2} dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → {' → '.join(roles)} → {out}

## Entradas obrigatórias

"""+'\n'.join('- '+x['nome']+' — '+(' ou '.join(x['opcoes']) if x['opcoes'] else {'@':'data','$':'reais positivos com até duas casas','#':'inteiro positivo','%':'inteiro de 0 a 100','':'texto'}[x['marca']]) for x in fs)+f"""

## Regras e aceite

{regra} Enviar o exemplo, aprovar em cada etapa e verificar a saída “{out}” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • {links}
""")
    backlog.append(f'- {cat} / [{nome}](../{root}{key}/README.md) — {prob}. {dias}–{dias*2} dias.')
assert len(projetos)==39 and len({p['id'] for p in projetos})==39
save(root+'catalogo.js','const projetos = '+json.dumps(projetos,ensure_ascii=False,indent=2)+';\nif(typeof module!=="undefined")module.exports=projetos;')
save('examples/synthetic-fixtures/cenarios.json',{p['id']:p['exemplo'] for p in projetos})
save('reports/product_backlog.md','\n'.join(backlog))

