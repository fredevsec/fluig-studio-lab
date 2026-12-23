const test = require('node:test');
const assert = require('node:assert/strict');
const {validarEnvio,interpretarChave,retomar}=require('./compras');
const dados={codigoColigada:'1',codigoFilial:'2',codigoCentroDeCusto:'01',codigoLocalEstoque:'03',
    IDPRD___1:'001',QUANTIDADE___1:'2',CODUNDCONTROLE___1:'UN',
    IDPRD___3:'007',QUANTIDADE___3:'1,25',CODUNDCONTROLE___3:'KG'};
function envio(campos={},ids=[1,3]){
    const valores={...dados,...campos};
    return validarEnvio({getValue:k=>valores[k],getChildrenIndexes:k=>{
        assert.equal(k,'tabela_itens');return ids;
    }},{estado:4,concluir:'true'});
}
test('rascunho incompleto',()=>assert.equal(validarEnvio({}, {estado:0,concluir:'false'}),undefined));
test('envio sem abrir tela',()=>assert.throws(()=>envio({codigoFilial:' '}),/codigoFilial/));
test('linhas não contíguas e unidades distintas',()=>assert.deepEqual(envio()[1],
    {NSEQITMMOV:2,IDPRD:'007',CODUND:'KG',QUANTIDADE:'1.25'}));
test('tabela vazia',()=>assert.throws(()=>envio({},[]),/item/));
test('índice repetido',()=>assert.throws(()=>envio({},[1,1]),/Índice/));
test('quantidade zero, negativa ou ambígua',()=>{
    for(const q of ['0','-1','1.000,00','texto'])assert.throws(()=>envio({QUANTIDADE___3:q}),/Quantidade/);
});
test('chave composta',()=>assert.equal(interpretarChave('1;401','1').IDMOV,'401'));
test('chave de outra coligada ou falha funcional',()=>{
    for(const s of ['2;401','ERRO','1;-1','1;2;3'])assert.throws(()=>interpretarChave(s,'1'),/Conciliar/);
});
test('falha parcial entre fornecedores',()=>assert.deepEqual([
    {estado:'confirmado',idMov:'7'}, {estado:'incerto',encontrados:0}, {estado:'pendente'}
].map(retomar),['gerar_pdf','conferir','reservar']));
test('pedido tardio conciliado',()=>assert.equal(retomar({estado:'incerto',encontrados:1,conteudoConfere:true}),'vincular_existente'));
test('duplicidade ou divergência suspende reenvio',()=>{
    for(const n of [1,2])assert.equal(retomar({estado:'incerto',encontrados:n}),'conferir');
});
test('só repetir se houver confirmação de ausência definitiva',()=>assert.equal(retomar({
    estado:'incerto',encontrados:0,encerradoSemGravacao:true}),'reservar'));
test('reserva ativa impede nova tentativa',()=>assert.equal(retomar({estado:'reservado'}),'aguardar'));
