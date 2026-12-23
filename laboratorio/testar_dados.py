from pathlib import Path
import sqlite3,json
base=Path(__file__).resolve().parent
q=[x for x in (base/'consultas_rm.sql').read_text(encoding='utf8').split(';') if x.strip()]
db=sqlite3.connect(':memory:')
db.executescript("""
CREATE TABLE PFUNC(CODCOLIGADA,CHAPA TEXT,NOME,CODPESSOA);
CREATE TABLE PPESSOA(CODIGO,EMAIL);
INSERT INTO PFUNC VALUES (1,'007','A',1),(2,'007','B',2);
INSERT INTO PPESSOA VALUES(1,'a@example.invalid');
CREATE TABLE FLAN(CODCOLIGADA,IDLAN,CODCOLCFO,CODCFO);
CREATE TABLE FCFO(CODCOLIGADA,CODCFO,NOME);
INSERT INTO FLAN VALUES(1,5,0,'001');
INSERT INTO FCFO VALUES(1,'001','Outro'),(0,'001','Compartilhado');
CREATE TABLE TMOV(CODCOLIGADA,IDMOV);
CREATE TABLE TITMMOV(CODCOLIGADA,IDMOV,NSEQITMMOV,IDPRD,QUANTIDADE);
INSERT INTO TMOV VALUES(1,4),(2,4);
INSERT INTO TITMMOV VALUES(1,4,2,9,3),(1,4,1,9,5),(2,4,1,9,8);
""")
def run(i,c=1,ch='007'):
    return db.execute(q[i],dict(COLIGADA=c,CHAPA=ch,IDLAN=5,IDMOV=4)).fetchall()
assert run(0)==[(1,'007','A','a@example.invalid')]
assert run(0,2)==[(2,'007','B',None)]
assert not run(0,ch='7')
assert run(1)==[(1,5,0,'001','Compartilhado')]
assert not run(1,2)
assert run(2)==[(1,4,1,9,5),(1,4,2,9,3)]
assert run(2,2)==[(2,4,1,9,8)]
rows=json.loads((base/'contratos.json').read_text(encoding='utf8'))
assert len(set(x['projeto'] for x in rows))==39 and len(set(x['area'] for x in rows))==12
print('7 cenários SQLite em memória OK. 39 propostas em 12 segmentos.')
