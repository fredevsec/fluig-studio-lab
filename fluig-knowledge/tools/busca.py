"""Busca local em resumos próprios. Exemplo: python tools/busca.py RM SaveRecord"""
from fontes import *
import sys,unicodedata
def tokens(s):
    return set(re.findall('[a-z0-9]+',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode()))
q=tokens(' '.join(sys.argv[1:]))-set('o a os as de da do dos das e em no na para como'.split())
if not q:sys.exit('Digite os termos de busca.')
rank=[]
for line in (base/'indexes/source_index.jsonl').read_text(encoding='utf8').splitlines():
    r=json.loads(line)
    t=tokens(r['title']+' '+r['source_id']+' '+r['subject'])
    score=len(q&(tokens(r['text'])|t))*10+len(q&t)
    if score:rank.append((score,r))
seen=set()
for _,r in sorted(rank,key=lambda a:-a[0]):
    if r['path'] in seen:continue
    seen.add(r['path'])
    print(r['source_id'],r['section'],r['path'],r['lines'])
    print(max(r['text'].splitlines() or [''],key=lambda s:len(q&tokens(s)))[:350])
    if len(seen)>=6:break
if not seen:print('Sem correspondência.')
