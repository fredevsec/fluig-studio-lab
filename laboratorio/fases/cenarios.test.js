const test = require('node:test');
const assert = require('node:assert/strict');
const {alcada,juncao,totalItens,respostaZoom,podeBaixar,sla} = require('./cenarios');

test('alçadas, recusa e revisão',()=>{
    const g={revisao:1,papel:'gestor',decisao:'aprovar'};
    const d={...g,papel:'direcao'};
    for(const n of [99999,100000]) assert.equal(alcada(n,1,[g]),'servico');
    assert.equal(alcada(100001,1,[g]),'direcao');
    assert.equal(alcada(100001,1,[g,d]),'servico');
    assert.equal(alcada(100001,2,[g,d]),'gestor');
    assert.equal(alcada(100001,1,[{...g,decisao:'recusar'}]),'recusada');
    assert.throws(()=>alcada(100001,1,[g,g]),/ordem/);
    assert.throws(()=>alcada(100001,1,[d]),/ordem/);
});

test('junção sem duplicação ou reentrada indevida',()=>{
    const a={rodada:2,ramo:'A',aprovada:true}, b={...a,ramo:'B'};
    const avaliar = (...lista)=>juncao(2,['A','B'],lista);
    assert.equal(avaliar(a,a,{...b,rodada:1}),'aguardar');
    assert.equal(avaliar(a,b),'liberar');
    assert.equal(avaliar(a,{...b,aprovada:false}),'revisao');
});

test('itens esparsos, inválidos e repetidos',()=>{
    const c={item___1:'A',quantidade___1:'2',centavos___1:'50',
             item___3:'C',quantidade___3:'1',centavos___3:'80'};
    assert.equal(totalItens([1,3],c),180);
    assert.throws(()=>totalItens([1,1],c),/item/);
    assert.throws(()=>totalItens([1,2],c),/item/);
    assert.throws(()=>totalItens([1],{...c,quantidade___1:'-1'}),/item/);
    assert.throws(()=>totalItens([1],{...c,centavos___1:Number.MAX_SAFE_INTEGER}),/total/);
});

test('zoom A B A',()=>{
    const a={geracao:3,filial:'A'};
    assert.equal(respostaZoom(a,{...a,geracao:1}),false);
    assert.equal(respostaZoom(a,{geracao:2,filial:'B'}),false);
    assert.equal(respostaZoom(a,a),true);
});

test('arquivo, destinatário, estado e vigência',()=>{
    const u={empresa:1,id:'teste',ativo:true};
    const d={empresa:1,versao:2,estado:'liberado',expira:10,leitores:['teste']};
    assert.ok(podeBaixar(u,d,2,9));
    for(const alteracao of [{empresa:2},{ativo:false},{id:'outro'}])
        assert.equal(podeBaixar({...u,...alteracao},d,2,9),false);
    assert.equal(podeBaixar(u,d,1,9),false);
    assert.equal(podeBaixar(u,d,2,10),false);
    assert.equal(podeBaixar(u,{...d,estado:'reprovado'},2,9),false);
});

test('SLA com seis combinações, duas empresas e corte histórico',()=>{
    const x={empresa:1,solicitacao:1,inicio:0,prazo:5,fim:5};
    const linhas=[1,2,3].flatMap(proposta=>[1,2].map(pedido=>({...x,proposta,pedido})));
    linhas.push({...x,empresa:2,fim:6},{...x,solicitacao:2,fim:12},
        {...x,solicitacao:3,prazo:null},{...x,solicitacao:4,cancelamento:3,fim:null});
    assert.deepEqual(sla(linhas,10),{concluidas:2,pontuais:1,vencidas:1,semPrazo:1,taxa:0.5});
    assert.equal(sla(linhas,1).taxa,null);
    assert.throws(()=>sla([x,{...x,fim:7}],10),/divergência/);
});
