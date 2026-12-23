"""Inventário local de evidências de implementação. Não certifica a segurança."""
from pathlib import Path
import re,csv
base=Path(__file__).resolve().parents[1]
projetos=sorted((base/'eclipse-fluig/luna-38/projetos').glob('Fluig_*'))+[base/'eclipse-fluig/piloto/projetos/Fluig_ferias']
regras=[
 ('Validação servidor','events/validateForm.js',r'function validateForm\('),
 ('Envio e rascunho','events/validateForm.js','WKCompletTask'),
 ('Atividade','events/validateForm.js','WKNumState'),
 ('Etapa anterior','events/validateForm.js','aprovação do gestor|Aprovação anterior'),
 ('Modo consulta','events/enableFields.js','VIEW'),
 ('Saída textual','customizado.js','textContent'),
 ('Contexto da tela','events/displayFields.js',r'customHTML\.append'),
 ('Usuário da sessão','events/displayFields.js','WKUser')]
linhas=[]
for p in projetos:
    form=p/'forms'/p.name[6:]
    for controle,arq,regra in regras:
        f=form/arq
        n=next((i for i,l in enumerate(f.read_text(encoding='utf8').splitlines(),1) if re.search(regra,l,re.I)),None)
        linhas.append([p.name,controle,str(f.relative_to(base)),n or 'revisar'])
with (base/'laboratorio/controles-fluig.csv').open('w',encoding='utf-8-sig',newline='') as arq:
    w=csv.writer(arq,delimiter=';')
    w.writerow(['Projeto','Indício de implementação','Arquivo','Linha'])
    w.writerows(linhas)
print(len(projetos),len(linhas),sum(l[-1]=='revisar' for l in linhas))
for l in linhas:
    if l[0]=='Fluig_ferias' or l[0]=='Fluig_cotacao':print(l[0],l[1],l[-1])
