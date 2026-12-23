"""Inventário estático. Lê blobs por hash sem checkout e pacotes em memória."""
from fontes import *
import sys,io,subprocess,zipfile,stat,collections,datetime
from pathlib import PurePosixPath
sys.path.insert(0,str(base.parent/'laboratorio'))
from processo import analisar
tmp=temp/'catalogo-69'
objects={}
records=[]
summary={}
skills=[]
omit=re.compile(r'(?i)(?:password|passwd|senha|api[_-]?key|secret|access[_-]?token)\s*["\']?\s*[:=]\s*["\'][^"\'\n]+|BEGIN [A-Z ]*PRIVATE KEY|[\w.+%-]+@[\w.-]+\.[a-zA-Z]{2,}|\b\d{3}\.\d{3}\.\d{3}-\d{2}\b')
formats='md js html ftl css java xml json properties ts go prw tlpp yml yaml jrxml rptdesign process bpmn info txt project classpath'.split()
def blobs(k):
    if k=='R15' or k.startswith('X'):
        file=temp/('stash.json' if k=='R15' else k+'.json')
        for name,v in sorted(json.loads(file.read_text(encoding='utf8')).items()):
            if k!='R15' or name.startswith('solicitacao-compra-rm/'):
                yield name,v.encode('utf8')
        return
    git=['git','--git-dir',str(tmp/k)]
    lines=subprocess.check_output(git+['ls-tree','-rz','HEAD']).split(b'\0')
    entries=[line.split(b'\t',1) for line in lines if line]
    hashes=[x.split()[2] for x,n in entries if x.startswith(b'100')]
    p=subprocess.Popen(git+['cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    try:
        for x,n in entries:
            if not x.startswith(b'100'): continue
            p.stdin.write(x.split()[2]+b'\n')
            p.stdin.flush()
            length=int(p.stdout.readline().split()[2])
            b=p.stdout.read(length)
            assert p.stdout.read(1)==b'\n'
            yield n.decode('utf8','replace'),b
    finally:
        p.stdin.close()
        p.wait()
def examine(k,n,b,depth=0):
    if len(records)>65000:raise RuntimeError('Limite de registros')
    name=PurePosixPath(n).name
    typ=name.lower().split('.')[-1]
    digest=sha(b)
    rec=dict(id=k,path=n,sha256=digest,size=len(b),type=typ if len(typ)<18 else 'outro',lines=0)
    records.append(rec)
    if typ in ('zip','war'):
        rec['mode']='pacote em memória'
        if depth>=2 or len(b)>60_000_000 or not zipfile.is_zipfile(io.BytesIO(b)):
            rec['mode']='apenas metadados'
            return
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            entries=z.infolist()
            if len(entries)>4000 or sum(i.file_size for i in entries)>130_000_000:
                rec['mode']='limite de volume'
                return
            for i in entries:
                path=i.filename.replace('\\','/')
                if i.is_dir():continue
                if path.startswith('/') or ':' in path or '..' in path.split('/') or stat.S_ISLNK(i.external_attr>>16) or i.file_size>16000000 or i.file_size>max(i.compress_size*200,1024000) or i.flag_bits&1:
                    rec['skipped']=rec.get('skipped',0)+1
                    continue
                if re.search(r'(?i)(/node_modules/|/__MACOSX/|/\.git/|/\.metadata/|\.pem$|\.key$|\.pfx$)',path):continue
                try: child=z.read(i)
                except (RuntimeError,zipfile.BadZipFile,NotImplementedError):continue
                examine(k,n+'!/'+path,child,depth+1)
        return
    if typ not in formats+['readme','license','notice'] or len(b)>1500000 or b'\x00' in b[:512] or re.search(r'(node_modules|\.min\.|/vendor/|/target/|/\.git/|c3p0-|/jquery[^/]*\.js|/dist/|\.vscode/servers)',n,re.I):
        rec['mode']='metadados'
        return
    try:v=b.decode('utf-8-sig')
    except UnicodeDecodeError:v=b.decode('latin1')
    rec['lines']=len(v.splitlines())
    rec['mode']='leitura estática'
    if not omit.search(v) and not re.search(r'(?i)(?:usuario|username|token|pwd|credential|login|password|senha|secret)\s*[:=]|@author|(?:\d{1,3}\.){3}\d{1,3}|(?:^|/)(?:\.env|credentials|secrets)|[0-9]{11,}',v) and not re.search('(?i)credential|config.local|secrets|oauth|private|autor.txt',n):
        if digest not in objects:
            area='community' if k.startswith('R') and 17<=int(k[1:])<=21 else 'official'
            dest=Path('sources',area,digest[:2],digest+'.blob')
            obj=base/dest
            obj.parent.mkdir(parents=True,exist_ok=True)
            if not obj.exists():obj.write_bytes(b)
            objects[digest]=dest.as_posix()
        rec['object']=objects[digest]
    if typ=='process':
        try:
            a=analisar(b)
            if k=='R17':
                for block in a['blocos']:
                    if ' Avalia' in block.get('name',''):block['name']='Avaliação'
            rec['bpm']=a
        except Exception as exc:rec['parse']=type(exc).__name__
    if typ in ('js','ts','ftl','html','java','md','prw','go','xml','properties','info','yml','yaml','bpmn','process'):
        signals={}
        for m in re.finditer(r'\b(?:createDataset|defineStructure|onSync|DatasetFactory|addColumn|displayFields|enableFields|validateForm|beforeTaskSave|beforeStateEntry|afterProcessCreate|beforeSendValidate|servicetask\d+|hAPI|SaveRecord|ReadRecord|ReadView|reloadZoomFilterValues|zoom|tablename|name=|wdkAddChild|getChildrenIndexes|SuperWidget|bindings|application\.uiwidget|startProcess|throw|catch|log\.info|addRow|WSRESTFUL|@Path|@Component|func |function |BpmnProcess|SequenceFlow|PO UI|Fluig Studio|DataServer|context/|MIT License)\b',v,re.I):
            label=m.group().strip()
            if label not in signals:signals[label]=v.count('\n',0,m.start())+1
            if len(signals)>=22:break
        if signals:rec['signals']=signals
        if typ=='html':
            rec['fields']=list(dict.fromkeys(re.findall(r'(?i)<(?:input|select|textarea)\b[^>]*?\bname=["\']([\w.-]{1,65})',v)))[:22]
        if typ=='js' and 'dataset' in n.lower():
            rec['columns']=list(dict.fromkeys(re.findall(r"""addColumn\(["']([\w.]+)""",v)))[:20]
    if name=='SKILL.md' and k=='R01':
        deps=sorted(set(re.findall(r'(?:context|references|assets|scripts)/[\w./-]+\.(?:md|json|js|ftl|html|css|properties)',v)))
        skills.append((n,rec['lines'],deps))
for logfile in sorted((base/'inventory/log').glob('*.json')):
    k=logfile.stem
    info=read(logfile)
    if 'rev' not in info:continue
    start=len(records)
    for name,b in blobs(k):
        examine(k,name,b)
    subset=records[start:]
    date=''
    if k.startswith('R') and k!='R15':
        date=subprocess.check_output(['git','--git-dir',str(tmp/k),'log','-1','--format=%cs'],text=True).strip()
    save('inventory/trees/'+k+'.jsonl','\n'.join(json.dumps(x,ensure_ascii=False) for x in subset))
    summary[k]=dict(files=len(subset),static=sum(x['lines']>0 for x in subset),blobs=sum('object' in x for x in subset),date=date,
        diagrams=[r['bpm']['processo'] for r in subset if 'bpm' in r],packages=sum(x['type'] in ('zip','war') for x in subset))
    print(k,summary[k],flush=True)
save('inventory/stats.json',summary)
save('inventory/skills.json',skills)

