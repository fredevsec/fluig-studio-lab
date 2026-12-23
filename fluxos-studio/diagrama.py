from pathlib import Path
from copy import deepcopy
import xml.etree.ElementTree as ET
import re,unicodedata
def chave(s):
    return re.sub('[^a-z0-9]+','_',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip('_')
def diagrama(modelo,p,code,actions):
    for _,(prefix,uri) in ET.iterparse(modelo,events=['start-ns']):
        ET.register_namespace(prefix,uri)
    root=ET.parse(modelo).getroot()
    root.set('xmlns:al','http://eclipse.org/graphiti/mm/algorithms')
    diagram,process=root[:2]
    shapes=diagram.findall('children')
    objects={o.get('id'):o for o in root[2:]}
    edges=diagram.findall('connections')
    template=ET.fromstring(objects['exclusivegateway14'].get('condition'))[0]
    n=len(actions)
    assert n==len(p['papeis']) and n in (2,3)
    diagram.set('name','wf_'+code)
    diagram.find('graphicsAlgorithm').attrib.update(width='1550',height='1050')
    process.attrib.update(id='wf_'+code,name=p['nome'],category=p['categoria'],formSource='local',cardIndex=code,descriptorFields='<list/>')
    for key in ['serverId','formType']:process.attrib.pop(key,None)
    def group(v,g):
        return re.sub('<groupId>.*?</groupId>','<groupId>'+g+'</groupId>',v)
    process.set('managerAssignmentController',group(process.get('managerAssignmentController'),'grp_gestao_'+chave(p['categoria'])))
    for obj in root[2:]:root.remove(obj)
    for e in shapes+edges:diagram.remove(e)
    idx={}; nodes={}; pics={}; links=[]
    def node(i,name,x=None,y=None,ident=None,role=None):
        pic=deepcopy(shapes[i])
        link=pic.find('link')
        obj=deepcopy(objects[link.get('businessObjects')])
        ident=ident or obj.get('id')
        obj.attrib.update(id=ident,name=name)
        link.set('businessObjects',ident)
        for k in ['incoming','outgoing','prazoConclusao','condition']:obj.attrib.pop(k,None)
        if 'expediente' in obj.attrib:obj.set('expediente','')
        if role=='Solicitante':
            for key in ['managerMechanism','managerAssignmentControllerString']:obj.set(key,objects['task6'].get(key))
        elif role:obj.set('managerAssignmentControllerString',group(obj.get('managerAssignmentControllerString'),'grp_'+chave(p['categoria'])+'_'+chave(role)))
        j=len(idx)
        for a in pic.findall('anchors'):
            for key in ('outgoingConnections','incomingConnections'):a.attrib.pop(key,None)
            ref=a.get('referencedGraphicsAlgorithm')
            if ref:a.set('referencedGraphicsAlgorithm',ref.replace(f'@children.{i}/',f'@children.{j}/'))
        if x is not None:pic.find('graphicsAlgorithm').attrib.update(x=str(x),y=str(y))
        for g in pic.iter('graphicsAlgorithm'):
            if 'value' in g.attrib:g.set('value',name)
        idx[ident]=j;nodes[ident]=obj;pics[ident]=pic
        diagram.insert(j+1,pic);root.append(obj)
        links.append(f'/0/@children.{j}/@link')
    for j,name in enumerate(['Solicitante']+p['papeis']):node(3-j,name)
    node(4,'Início',423,258)
    node(5,'Corrigir solicitação',1010,237)
    tasks=['task7','task9','task10'][:n]
    gates=['exclusivegateway11','exclusivegateway14','exclusivegateway16'][:n]
    ys=[466,630,810]
    for j,task in enumerate(tasks):
        y=ys[j]
        node([6,8,9][j],actions[j],388,y-(46 if j==0 else 38),role=p['papeis'][j])
        node([10,13,15][j],'Decisão',665,y-30)
        node(14,'Recusado',865,y-17,'endcancel'+str(30+j))
    node(11,'Concluído',509,ys[n-1]+46)
    def add(e,k,v):e.set(k,(e.get(k,'')+' '+v).strip())
    def edge(src,dst,label='',points=()):
        k=len(diagram.findall('connections'))
        fid='flow'+str(50+k)
        flow=deepcopy(objects['flow20'])
        flow.attrib.update(id=fid,sourceRef=src,targetRef=dst)
        if label:flow.set('name',label)
        root.append(flow)
        pic=deepcopy(edges[0]);pic.find('link').set('businessObjects',fid)
        pic.find('connectionDecorators/graphicsAlgorithm').set('value',label)
        for side,ident,direction in [('start',src,'outgoing'),('end',dst,'incoming')]:
            pic.set(side,f'/0/@children.{idx[ident]}/@anchors.0')
            add(nodes[ident],direction,fid)
            add(pics[ident].find('anchors'),direction+'Connections',f'/0/@connections.{k}')
        for x,y in points:ET.SubElement(pic,'bendpoints',x=str(x),y=str(y))
        diagram.insert(list(diagram).index(diagram.find('colors')),pic)
        links.append(f'/0/@connections.{k}/@link')
    edge('startevent5','task7')
    edge('task6','task7','Reenviar',[(1063,352),(485,352)])
    for j,task in enumerate(tasks):
        gate=gates[j];y=ys[j]
        edge(task,gate)
        cond=ET.Element('list')
        for order,(v,l,dest,bends) in enumerate([
            ('aprovar','Aprovar',tasks[j+1] if j+1<n else 'endevent12',[(695,y+65),(441,y+65)] if j+1<n else [(630,y+64)]),
            ('devolver','Devolver','task6',[(695,y-62),(1130+j*115,y-62),(1130+j*115,308-j*32)]),
            ('recusar','Recusar','endcancel'+str(30+j),[])],1):
            item=deepcopy(template)
            item.find('order').text=str(order)
            item.find('targetTask').text=dest
            item.find('expression').text=f'hAPI.getCardValue("decisao_{task[4:]}") == "{v}"'
            cond.append(item);edge(gate,dest,l,bends)
        nodes[gate].set('condition',ET.tostring(cond,encoding='unicode').replace('"','&quot;'))
    diagram.set('pictogramLinks',' '.join(links))
    ET.indent(root)
    return ET.tostring(root,encoding='ASCII',xml_declaration=True)
