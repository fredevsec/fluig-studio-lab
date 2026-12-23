from pathlib import Path
import json,re,hashlib
base=Path(__file__).resolve().parents[1]
temp=Path.home()/'AppData/Local/Temp/fluig-estudo-141226'
ids={}
for line in (base.parent/'FLUIG_CODEX_BASE_DE_CONHECIMENTO.md').read_text(encoding='utf-8-sig').splitlines():
    if re.match(r'^\| [RDPCME]\d\d ',line):
        fields=[s.strip() for s in line.split('|')[1:-1]]
        k=fields[0]
        ids[k]=(fields[1],fields[-3],fields[-2])
assert len(ids)==69
def save(path,data):
    p=base/path
    p.parent.mkdir(parents=True,exist_ok=True)
    if not isinstance(data,str):
        data=json.dumps(data,ensure_ascii=False,indent=2)
    p.write_text(data.rstrip()+'\n',encoding='utf8')
def sha(data):
    return hashlib.sha256(data).hexdigest()
def read(path):
    return json.loads((base/path).read_text(encoding='utf8'))
