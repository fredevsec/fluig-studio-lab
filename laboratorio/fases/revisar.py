from pathlib import Path
import json,csv,sqlite3
base=Path(__file__).resolve().parent
def read(f):return json.loads(f.read_text(encoding='utf8'))
contratos=read(base.parent/'contratos.json')
catalogo=base.parents[1]/'fluig-knowledge/examples/original-implementations'
projetos={p['nome']:p for p in map(read,catalogo.glob('*/*/projeto.json'))}
assert len(projetos)==len(contratos)==39
controles={
 'RH':'Restringir ao vínculo e unidade. Separar documentos de saúde.',
 'Financeiro':'Restringir comprovantes e mascarar dados bancários.',
 'Compras':'Separar ofertas por fornecedor e rodada.',
 'Fornecedores':'Restringir documentos e dados de representantes.',
 'Comercial':'Isolar carteira, cliente e contatos pessoais.',
 'Qualidade':'Limitar identificação de pessoas nas evidências.',
 'Logística':'Restringir endereços e dados de entrega.',
 'Jurídico':'Segregar minutas por parte, revisão e permissão.',
 'TI':'Excluir credenciais de anexos e histórico.',
 'GED':'Revalidar permissão por revisão e download.',
 'Integrações':'Limitar payload e conferir empresa no servidor.',
 'Portais':'Aplicar escopo antes de exibir ou agregar dados.'}
with (base/'privacidade.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';')
    w.writerow(['Área','Processo','Finalidade proposta','Campos de negócio candidatos além da identidade Fluig','Participantes propostos','Controle sugerido','Controlador e operador','Base legal','Retenção e descarte','Evidência HML'])
    for r in contratos:
        p=projetos[r['projeto']]
        assert r['area']==p['categoria']
        w.writerow([r['area'],r['projeto'],p['problema'],', '.join(x['nome'] for x in p['campos']),' → '.join(p['papeis']),controles[r['area']],*['Pendente']*4])
db=sqlite3.connect(':memory:')
db.executescript("""
CREATE TABLE compras(empresa,filial,numero,fornecedor,loja);
INSERT INTO compras VALUES('A','01','001','F','01'),('A','02','001','F','02');
CREATE TABLE pedido(numero INTEGER PRIMARY KEY,referencia TEXT);
INSERT INTO pedido VALUES(100,'CLI-01'),(101,'CLI-01');
CREATE TABLE posicao(pedido,geral,item);
INSERT INTO posicao VALUES(1,'A','A'),(1,'A','B'),(2,'C','C');
""")
assert db.execute("SELECT loja FROM compras WHERE empresa=? AND filial=? AND numero=?",('A','02','001')).fetchall()==[('02',)]
assert db.execute("SELECT COUNT(*) FROM pedido WHERE referencia=?",('CLI-01',)).fetchone()==(2,)
assert db.execute("SELECT DISTINCT pedido FROM posicao WHERE geral<>item").fetchall()==[(1,)]
with (base/'dicionario.csv').open(encoding='utf8') as f:
    rows=list(csv.DictReader(f,delimiter=';'))
    assert len(set(x['ERP'] for x in rows))==4 and all(x['fonte'].startswith('https://centraldeatendimento.totvs.com/') for x in rows)
print(len(rows),'mapeamentos, 39 fichas de privacidade, 3 cenários conceituais SQLite OK')
