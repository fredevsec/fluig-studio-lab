"""Leitura estática de exportações XMI clássicas. Nenhum script é executado."""
from pathlib import Path, PurePosixPath
from collections import Counter
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import argparse, json

def analisar(xml, scripts=None):
    if len(xml)>16_000_000 or b'<!DOCTYPE' in xml.upper():
        raise ValueError('XML excede o limite ou usa DTD')
    raiz=ET.fromstring(xml)
    def tipo(a):
        return a.tag.split('}')[-1]
    processos=[a for a in raiz if tipo(a)=='BpmnProcess']
    if len(processos)!=1:
        raise ValueError('Formato não reconhecido. Esperado um BpmnProcess no XMI.')
    proc=processos[0]
    ids=Counter(a.get('id') for a in raiz if a.get('id'))
    alertas=['ID repetido: '+k for k,v in ids.items() if v>1]
    blocos={a.get('id'):a for a in raiz if a.get('id') and tipo(a) not in
            ('BpmnProcess','BpmnPool','BpmnSwimLane','Diagram','SequenceFlow')}
    fluxos=[]
    notas=[]
    anexos=[]
    nos=[]
    for a in raiz:
        if tipo(a)!='SequenceFlow':
            continue
        src,dst=a.get('sourceRef'),a.get('targetRef')
        if src not in blocos or dst not in blocos:
            alertas.append(f"Referência ausente em {a.get('id')}: {src} → {dst}")
            continue
        par=[src,dst]
        if any(tipo(blocos[k])=='BpmnAnnotation' for k in par):
            notas.append(par)
        else:
            fluxos.append(par)
    for key,a in blocos.items():
        if tipo(a)=='BpmnAnnotation':
            continue
        script=a.get('scriptFileName')
        if script and scripts is not None and script not in scripts:
            alertas.append('Script não localizado no workflow: '+script)
        pai=a.get('parentTask')
        if pai:
            if pai not in blocos:
                alertas.append('Tarefa pai ausente: '+pai)
            else:
                anexos.append([pai,key])
                if key not in blocos[pai].get('attachedEvents','').split():
                    alertas.append('Conferir vínculo do evento '+key)
        for evento in a.get('attachedEvents','').split():
            if evento not in blocos or blocos[evento].get('parentTask')!=key:
                alertas.append('Conferir evento anexado a '+key+': '+evento)
        nos.append(dict(classe=tipo(a),**{k:a.get(k) for k in (
            'id','name','type','scriptFileName','executionAttempts','serviceName') if a.get(k)}))
    inicio={n['id'] for n in nos if n['classe']=='BpmnStartEvent'}
    finais={n['id'] for n in nos if n['classe']=='BpmnEndEvent'}
    def alcance(pontos,arestas):
        vistos=set(pontos)
        while True:
            novos={b for a,b in arestas if a in vistos}-vistos
            if not novos:
                return vistos
            vistos.update(novos)
    arestas=fluxos+anexos
    if not inicio or not finais:
        alertas.append('Conferir início e fim no editor')
    acessiveis=alcance(inicio,arestas)
    terminam=alcance(finais,[(b,a) for a,b in arestas])
    for n in nos:
        if n['id'] not in acessiveis:
            alertas.append('Sem caminho identificado desde o início: '+n['id'])
        if n['id'] not in terminam:
            alertas.append('Sem caminho identificado até o fim: '+n['id'])
    return dict(processo=proc.get('id'),versao=proc.get('version'),formulario=proc.get('formSource'),
                blocos=nos,transicoes=fluxos,eventos_anexados=anexos,anotacoes=notas,alertas=alertas)

def inspecionar(arquivo, prefixo='',nivel=0):
    with ZipFile(arquivo) as z:
        itens=z.infolist()
        if sum(i.file_size for i in itens)>250_000_000:
            raise ValueError('Pacote superior a 250 MB descompactado')
        for i in itens:
            nome=i.filename
            if nome.endswith('.process'):
                pasta=PurePosixPath(nome).parent.parent/'scripts'
                scripts={PurePosixPath(n).name for n in z.namelist() if PurePosixPath(n).parent==pasta}
                yield dict(arquivo=prefixo+nome,**analisar(z.read(i),scripts))
            elif nome.endswith('.zip') and nivel==0 and i.file_size<20_000_000:
                yield from inspecionar(BytesIO(z.read(i)),prefixo+nome+'!/',1)

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('arquivo',type=Path)
    f=cli.parse_args().arquivo
    if f.suffix=='.process':
        pasta=f.parent.parent/'scripts'
        rel=[analisar(f.read_bytes(),{p.name for p in pasta.glob('*.js')} if pasta.exists() else None)]
    else:
        rel=list(inspecionar(f))
    print(json.dumps(rel,ensure_ascii=False,indent=2))
    if not rel:
        cli.error('Nenhum diagrama .process localizado')
