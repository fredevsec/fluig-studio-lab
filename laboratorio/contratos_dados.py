from pathlib import Path
import json
base=Path(__file__).resolve().parents[1]
refs="""Título|Fornecedor, vencimento, saldo|título já liquidado
Despesa|Categoria, limite aplicável|comprovante duplicado
Viagem|Adiantamento, moeda|gastos sem conciliação
Produto|Descrição, unidade, categoria|produto inativo
Item|Descrição, unidade de comparação|unidades incompatíveis
Requisição|Proposta, total e rodada|proposta substituída
Candidato fictício|Vaga, cargo|candidato sem vaga
Matrícula|Vínculo, unidade|contrato já encerrado
Identidade autenticada|Nome, chapa, filial e coligada|dois vínculos ativos
Identidade autenticada|Jornada, gestor|horário sobreposto
Código|Empresa, segmento|cadastro em outra loja
Cliente|Condição, tabela de preços|preço vencido
Conta|Responsável, carteira|conta sem acesso
Código|Empresa, classificação|parceiro duplicado
Fornecedor|Documento, validade|certificado vencido
Entrega|Fornecedor, pedido|entrega de outro fornecedor
Desvio|Área, responsável|desvio encerrado
Procedimento|Revisão vigente, autor|edição concorrente
Controle|Área, auditor|evidência restrita
Item e armazém|Saldo, unidade|saldo alterado no envio
Pedido|Volumes previstos e destino|pedido bloqueado
Carga|Origem, destino|carga entregue
Contrato|Parte, vigência|aditivo vigente
Contrato|Versão, valor|minuta substituída
Serviço|Fila, prioridade padrão|serviço indisponível
Chamado|Equipe, situação|chamado encerrado
Documento|Pasta, revisão|acesso negado
Documento|Revisão, aprovador|revisão obsoleta
Empresa e filial|Centros de custo permitidos|filial compartilhada
Coligada e referência|IDMOV, situação|retorno incerto
Unidade e vínculo|Situação do contrato|estabelecimento divergente
Loja e título|Valor, situação|título já enviado
Componente|Público, configuração|instância duplicada
Indicador e período|Meta, realizado|meta zero
Público|Canais autorizados|grupo restrito
Cliente e pedido|Situação, previsão|pedido de outra conta
Fornecedor, série e número|Recebimento, situação|nota repetida
Série|Produto, validade|ocorrência após validade
Equipamento|Local, técnico|ordem já aberta""".splitlines()
rows=[]
for line in (base/'fluig-knowledge/tools/catalogo.txt').read_text(encoding='utf8').splitlines():
    if '|' not in line:area=line;continue
    name,_,_,_,out,_=line.split('|')
    key,fields,test=refs[len(rows)].split('|')
    rows.append(dict(area=area,projeto=name,filtro=key,retorno=fields,teste=test,resultado_proposto=out))
assert len(rows)==len(refs)==39
(base/'laboratorio/contratos.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
text='# Contratos de autopreenchimento • propostas locais\n'
for r in rows:
    text+=f"""
## {r['area']} • {r['projeto']}

Proposta de consulta por {r['filtro']} dentro do escopo autorizado. Preencher ou sugerir {r['retorno']}. Testar {r['teste']} antes da aprovação. Resultado de negócio a confirmar • {r['resultado_proposto']}. Validar chave, fonte e campos no dicionário da instalação.
"""
(base/'rag/fontes/Autopreenchimento por projeto.md').write_text(text,encoding='utf8')
