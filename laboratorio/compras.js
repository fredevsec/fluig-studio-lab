// Modelo didático de regras puras. Sem acesso ao Fluig ou ao RM.
'use strict';

function obrigatorio(valor, campo) {
    var texto = valor == null ? '' : String(valor).trim();
    if (!texto) throw Error('Preencha ' + campo);
    return texto;
}

function itensParaMovimento(indices, ler) {
    if (!indices.length) throw Error('Inclua ao menos um item');
    var itens = [], vistos = {};
    for (var i = 0; i < indices.length; i++) {
        var id = String(indices[i]);
        if (!/^[1-9]\d*$/.test(id) || vistos[id]) throw Error('Índice inválido');
        vistos[id] = true;
        var sufixo = '___' + id;
        var qtd = obrigatorio(ler('QUANTIDADE' + sufixo), 'quantidade').replace(',', '.');
        if (!/^\d+(\.\d+)?$/.test(qtd) || !isFinite(Number(qtd)) || Number(qtd) <= 0)
            throw Error('Quantidade inválida na linha ' + id);
        itens.push({
            NSEQITMMOV: i+1,
            IDPRD: obrigatorio(ler('IDPRD' + sufixo), 'produto'),
            CODUND: obrigatorio(ler('CODUNDCONTROLE' + sufixo), 'unidade'),
            QUANTIDADE: qtd
        });
    }
    return itens;
}

// Modelo de prova com identificadores do exemplo, a substituir na implantação.
function validarEnvio(form, contexto) {
    if (String(contexto.concluir) !== 'true') return;
    if (['0','4'].indexOf(String(contexto.estado)) < 0) return;
    ['codigoColigada','codigoFilial','codigoCentroDeCusto','codigoLocalEstoque'].forEach(function(k) {
        obrigatorio(form.getValue(k), k);
    });
    return itensParaMovimento(form.getChildrenIndexes('tabela_itens'), function(k) {
        return form.getValue(k);
    });
}

function interpretarChave(retorno, coligada) {
    var partes = /^(\d+);([1-9]\d*)$/.exec(String(retorno).trim());
    if (!partes || partes[1] !== String(coligada)) throw Error('Conciliar retorno no RM');
    return {CODCOLIGADA: partes[1], IDMOV: partes[2]};
}

// Decide o próximo passo. Reserva atômica e persistência pertencem ao integrador.
function retomar(grupo) {
    if (grupo.estado === 'confirmado' && grupo.idMov)
        return grupo.pdf ? 'concluido' : 'gerar_pdf';
    if (grupo.idMov) return 'conferir';
    if (grupo.estado === 'pendente') return 'reservar';
    if (grupo.estado === 'reservado') return 'aguardar';
    if (grupo.estado !== 'incerto') return 'conferir';
    if (grupo.encontrados === 1 && grupo.conteudoConfere === true) return 'vincular_existente';
    if (grupo.encontrados === 0 && grupo.encerradoSemGravacao === true) return 'reservar';
    return 'conferir';
}

module.exports = {validarEnvio, itensParaMovimento, interpretarChave, retomar};
