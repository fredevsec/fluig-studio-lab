from rag import Encoder, load, search

e=Encoder()
general,_=load('geral')
project,_=load('cliente')
tem_cliente=len(general)<len(project)
if not tem_cliente:print('Sem material em rag/cliente. Consultas do cliente ignoradas.')
assert all(d['scope']=='geral' for d in general)
assert sum(d['title']=='CATALOGO-FLUIGGERS' for d in general)==54
cases=[
 ('Qual o caminho de servicetask18 para intermediateerror19 em solicitacao_compra?', 'geral','Diagramas Fluig','solicitacao_compra • versão do exemplo 1'),
 ('Para que serve rm_consulta_produto e qual o retorno de EstPrdDataBR?', 'geral','pratica-datasets','Mapa de consultas por DataServer no RM'),
 ('Como validar um formulário em movimentação em bloco sem displayFields?', 'geral','pratica-formularios','Inicialização, rascunho e movimentação em bloco'),
 ('Qual DataServer para alteração de férias FopfuferiasData?', 'geral','pratica-rm','Funcionário, alteração de férias e lançamento'),
 ('Como tratar throw no beforeStateLeave?', 'geral','pratica-bpm','Escolher o evento que bloqueia a movimentação'),
 ('Qual o papel do jQuery Migrate no Voyager?', 'geral','pratica-versoes','Voyager e compatibilidade de JavaScript'),
 ('Onde está o projeto wgtCadastroPessoas?', 'geral','CATALOGO-FLUIGGERS','Cadastro de pessoas'),
 ('Como evitar duplicar pedidos por fornecedor se o RM falhar?', 'cliente', 'Portal de Compras','p. 2'),
 ('Como documentar constraints de datasets em JavaScript no Git Mantra?', 'geral','git-mantra','p. 49'),
 ('Quais os parâmetros de RealizarConsultaSQL?', 'geral','Notas TOTVS','Consulta SQL no RM'),
 ('Como o fornecedor participa de uma nova rodada de negociação?', 'cliente','Portal de Compras','p. 3'),
 ('O que é MovMovimentoTBCData?', 'geral','Notas TOTVS','Movimentos no RM'),
 ('Qual a previsão de neve em Saturno?', 'geral',None,None),
 ('Widget de previsão do tempo no Fluig', 'geral','CATALOGO-FLUIGGERS','Widget de previsão do tempo')
]
tem_mantra=any(d['title']=='git-mantra' for d in general)
if not tem_mantra:print('Sem rag/fontes/git-mantra.pdf. Consulta ignorada.')
feitas=0
failed=[]
for q,s,t,p in cases:
    if s=='cliente' and not tem_cliente or t=='git-mantra' and not tem_mantra:continue
    feitas+=1
    docs=search(e,q,s)
    print(q,[(d['title'][:16],d['loc'][:25],d['similaridade']) for d in docs])
    if t is None:
        if docs: failed.append(q)
    elif not any(t in d['title'] and p==d['loc'] for d in docs):
        failed.append(q)
assert not failed,failed
print('OK', feitas,'de',len(cases),'consultas e escopos separados')

from pathlib import Path
import acervo
from collections import Counter
totals=Counter(d.get('collection','base') for d in general)
assert totals['biblioteca']==len(list(acervo.library()))
assert len({d['project'] for d in general if d.get('project','').startswith('Fluig_')})==39
assert all(d['scope']=='geral' for d in project if d.get('collection'))
extras=[
 ('ds_Ferias_Vinculo vinculosConfirmados','ds_Ferias_Vinculo.js'),
 ('wf_ferias exclusivegateway11 decisao_7','wf_ferias.process'),
 ('cotacao validateForm.js aprovar','validateForm.js'),
 ('ferias campo chapa html','ferias.html'),
 ('consultas_rm.sql CODCOLCFO FLAN','consultas_rm.sql'),
 ('R15 MovMovimentoTBCData','R15.md'),
 ('Qual o grupo real do gestor de ferias no servidor?',None),
 ('ds_ausente_teste_2026',None),
]
for q,expected in extras:
    found=search(e,q)
    print(q,[Path(d['source']).name for d in found[:3]])
    if expected is None:
        assert not found,q
    else:
        assert any(Path(d['source']).name==expected for d in found[:3]),q
        assert all(d['scope']=='geral' for d in found)
print('OK',len(extras),'consultas adicionais',totals)
fases=[
 ('hAPI.setCardValue beforeTaskSave','Fase 2','setCardValue'),
 ('Voyager OAuth signature_invalid standalone.xml','Fase 2','OAuth'),
 ('GED documentId sociableObjectId','Fase 2','sociableObjectId'),
 ('Datasul ped-venda cNrPedCli','Fase 3','Datasul'),
 ('WinThor PCPEDC PCPEDI rotina 2336','Fase 3','WinThor'),
 ('Protheus MATA120 rateio SC7','Fase 3','Protheus'),
 ('RM NSEQITMMOV CODLOC','Fase 3','RM'),
 ('defineStructure onMobileSync offline','Fase 4','offline'),
 ('idempotência timeout conciliação gravações','Fase 4','Idempotência'),
 ('LGPD finalidade hipótese legal','Fase 5','finalidade'),
 ('ANPD incidente dados pessoais','Fase 5','ANPD'),
 ('logs mínimos RAG','Fase 5','Logs mínimos')]
for q,title,loc in fases:
    ranking=search(e,q)
    if not any(d['title'].startswith(title) and loc in d['loc'] for d in ranking):
        failed.append((q,[d['loc'][:35] for d in ranking]))
assert not failed,failed
print('OK',len(fases),'consultas das fases 2 a 5')

avancadas = [
    (6, 'Alçadas', 'Como recalcular alçadas cumulativas após revisão do valor?'),
    (6, 'Junção', 'junção paralela devolução rodada anterior'),
    (7, 'Índices', 'índices esparsos e resposta tardia do zoom dependente'),
    (7, 'My Fluig', 'My Fluig offline reconexão conflito de revisão'),
    (8, 'Aprovação', 'republicação GED após reprovação documental'),
    (8, 'Matriz', 'autorização para download por versão destinatário'),
    (9, 'Widget', 'Widget público HTTP 403 WCMAPI.getServerURL'),
    (9, 'SLA', 'SLA pendências vencidas sem prazo denominador'),
    (10, 'Conversão', 'conversão de solicitações atualiza versão do formulário?'),
    (10, 'Rollback', 'rollback de pacote e conciliação após falha no ERP'),
]
for fase, secao, pergunta in avancadas:
    resposta = search(e, pergunta)
    assert all(d['scope']=='geral' for d in resposta)
    if not any(d['title'].startswith(f'Fase {fase} ') and d['loc'].startswith(secao) for d in resposta):
        failed.append((pergunta,[d['loc'][:30] for d in resposta]))
assert not failed, failed
print('OK', len(avancadas), 'consultas das fases 6 a 10')

from rag import records
assert project == list(records()), 'Índice divergente das fontes. Execute ./rag/fluig.ps1 -Indexar'
assert not any(acervo.SENSITIVE.search(d['text']) for d in general)
modelo = [d for d in general if Path(d['source']).name=='homologacao.csv']
assert len({d['loc'].split()[0] for d in modelo}) == len(modelo) == 23
assert all(d['kind']=='roteiro sem execução' for d in modelo)
for caso in ['A01','D01','D02','P01','B04','B05','F04','H04']:
    resultados=search(e,'homologacao.csv '+caso)
    assert any(d['loc'].startswith(caso+' ·') for d in resultados),caso
    assert not any(d.get('status') in ('REJECTED','BLOCKED','PENDING','DUPLICATE') for d in resultados)
print('OK índice atualizado, 23 casos separados e 8 consultas de homologação')

especialidades = {
    'fluig-seguranca': 'Revisão por operação autorização e anexos no servidor',
    'fluig-sql': 'SQL cardinalidade duplicidade de junção de pagamentos e itens',
    'fluig-homologacao': 'Homologação funcional critérios de saída aceite em HML',
    'fluig-deploy': 'Publicação e reversão de pacote Studio',
    'fluig-testes': 'Testes automatizados simular JS do servidor',
    'fluig-protheus': 'Protheus SC7 pedido com rateio MATA120',
    'fluig-datasul': 'Datasul mensagem 132 conciliação',
    'fluig-winthor': 'WinThor posição divergente entre cabeçalho e itens',
    'fluig-performance': 'Desempenho latência p95 aquecimento',
    'fluig-infraestrutura': 'Infraestrutura continuidade e restauração isolada',
    'fluig-mobile': 'My Fluig reconexão offline e perda de vínculo',
    'fluig-ui-ux': 'Interface acessibilidade foco após excluir linha',
    'fluig-monitoramento': 'Monitoramento operacional fila pendente mais antiga',
    'fluig-arquitetura': 'Arquitetura de soluções responsabilidades e isolamento',
    'fluig-lgpd': 'Inventário por finalidade tratamento de dados pessoais LGPD',
}
for nome, pergunta in especialidades.items():
    encontrados = search(e, pergunta)
    if not any(d['title']==nome and Path(d['source']).name=='SKILL.md' for d in encontrados):
        failed.append((nome,[d['title'] for d in encontrados]))
assert not failed, failed
print('OK',len(especialidades),'consultas de especialidades Fluig')
