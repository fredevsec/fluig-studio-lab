"""Aquisição de referências públicas em modo de leitura, sem checkout."""
from fontes import *
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit
import requests,os,subprocess,html
import pypdfium2 as pdf
import threading
lock=threading.Lock()
tmp=temp/'catalogo-69'
tmp.mkdir(parents=True,exist_ok=True)
def getgit(k):
    url=ids[k][2].split('/blob/')[0]
    assert re.fullmatch('https://github.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',url)
    p=tmp/k
    git=['git','-c','credential.helper=','-c','core.hooksPath=NUL']
    try:
        if not p.exists():
            subprocess.run(git+['clone','--quiet','--depth=1','--bare','--no-tags',url+'.git',str(p)],env=dict(os.environ,GIT_TERMINAL_PROMPT='0'),timeout=100,check=True,capture_output=True)
        rev=subprocess.check_output(git+['--git-dir',str(p),'rev-parse','HEAD'],text=True).strip()
        return dict(state='VERIFIED',url=url,rev=rev)
    except subprocess.CalledProcessError as e:
        return dict(state='BLOCKED',url=url,reason='Git '+str(e.returncode)+' '+('indisponível' if b'not found' in (e.stderr or b'').lower() else 'sem leitura'))
    except subprocess.TimeoutExpired:
        return dict(state='BLOCKED',url=url,reason='Tempo limite')
def page(k):
    url=ids[k][2].split('#')[0]
    data=dict(url=url,state='BLOCKED')
    try:
        with requests.get(url,timeout=(8,24),stream=True) as r:
            data.update(url=r.url,http=r.status_code)
            if r.status_code!=200:
                data['state']='NOT_FOUND' if r.status_code in (404,410) else 'BLOCKED'
                return data
            b=bytearray()
            for block in r.iter_content(65536):
                b.extend(block)
                if len(b)>55_000_000:
                    return dict(data,reason='Mais de 55 MB')
            data.update(size=len(b),sha=sha(b))
            if b.startswith(b'%PDF'):
                with lock, pdf.PdfDocument(bytes(b)) as doc:
                    extract=[]
                    for i in range(min(400,len(doc))):
                        pg=doc[i]
                        tp=pg.get_textpage()
                        txt=' '.join(tp.get_text_bounded().split())
                        tp.close()
                        pg.close()
                        if re.search('fluig',txt,re.I):
                            extract.append([i+1,txt])
                    data.update(pages=len(doc),hits=[i for i,t in extract])
                    txt=' '.join('p.'+str(i)+' '+t for i,t in extract)
                    if extract:
                        dest=base/'sources/publications'/(data['sha']+'.pdf')
                        dest.parent.mkdir(exist_ok=True,parents=True)
                        if not dest.exists(): dest.write_bytes(b)
                        data.update(local=dest.relative_to(base).as_posix())
            else:
                raw=b.decode('utf8','replace')
                txt=html.unescape(re.sub('<[^>]*>',' ',re.sub(r'<(script|style|noscript)\b.*?</\1>',' ',raw,flags=re.I|re.S)))
                txt=' '.join(txt.split())
                data['title']=' '.join(html.unescape(' '.join(re.findall(r'<title[^>]*>(.*?)</title>',raw,re.I|re.S))).split())[:150]
            pattern='fluig|TOTVS' if k[0]=='D' else 'fluig'
            data['state']='REFERENCE_ONLY' if re.search(pattern,txt,re.I) else 'PENDING'
            if k[0]!='D':
                clips=[txt[max(0,m.start()-65):m.end()+110] for m in re.finditer(pattern,txt,re.I)][:4]
                if k=='C06': clips=[txt[max(0,m.start()-25):m.end()+225] for m in re.finditer(r'shineray|sou energy|oba hortifruti',txt,re.I)][:7]
                data['check']=' / '.join(clips)[:920]
    except Exception as exc:
        data['reason']=type(exc).__name__
    return data
def task(k):
    if k=='R15':
        data=dict(state='VERIFIED',url=ids[k][2],rev='f5fa7e57025aa93f8662b922fe6fa02da5bc299d')
    elif k[0]=='R' and 'github.com/' in ids[k][2]:
        data=getgit(k)
    else:
        data=page(k)
    check=data.pop('check','')
    save('inventory/log/'+k+'.json',data)
    with lock:print(k,data['state'],data.get('http',''),data.get('title','')[:60],check,flush=True)
if __name__=='__main__':
    keys=list(dict.fromkeys(v[2].split('#')[0] for v in ids.values()))
    ks=[next(k for k,x in ids.items() if x[2].split('#')[0]==url) for url in keys]
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(task,ks))
