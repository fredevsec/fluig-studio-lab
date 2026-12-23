from fontes import *
import requests
for k,slug in re.findall(r'(X\d\d) • \[([a-z0-9-]+)\]',(base/'inventory/discovery.md').read_text(encoding='utf8')):
    api='https://git.fluig.com/rest/api/1.0/projects/SAMPLES/repos/'+slug
    info=dict(url='https://git.fluig.com/projects/SAMPLES/repos/'+slug+'/browse',state='BLOCKED')
    files={}
    try:
        rev=requests.get(api+'/commits?limit=1',timeout=12).json()['values'][0]['id']
        assert re.fullmatch('[0-9a-f]{40}',rev)
        names=requests.get(api+'/files?limit=1000&at='+rev,timeout=12).json()['values']
        for n in names:
            if not re.fullmatch(r'[\w./ -]+\.(md|process|js|html|ftl|css|properties|ts|prw)',n,re.I) or '..' in n or re.search(r'node_modules|bootstrap|jquery|\.min\.|vendor|/lib/',n,re.I):continue
            if len(files)>=40:break
            data=requests.get(api+'/browse/'+n,params=dict(limit=6000,at=rev),timeout=12).json()
            if data.get('isLastPage') and data.get('lines'):files[n]='\n'.join(x['text'] for x in data['lines'])
        if files:
            (temp/(k+'.json')).write_text(json.dumps(files),encoding='utf8')
            info.update(state='VERIFIED',rev=rev,listed=len(names))
    except Exception as exc:info.update(reason=type(exc).__name__)
    save('inventory/log/'+k+'.json',info)
    print(k,info,len(files))
