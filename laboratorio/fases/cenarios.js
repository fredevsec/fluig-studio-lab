// Simulações locais em Node, sem chamadas ao Fluig ou ERP.
function alcada(valor, revisao, votos) {
    if (!Number.isSafeInteger(valor) || valor <= 0) throw Error('valor');
    const ordem = valor <= 100000 ? ['gestor'] : ['gestor', 'direcao'];
    let pos = 0;
    for (const v of votos) {
        if (v.revisao !== revisao) continue;
        if (!ordem[pos] || v.papel !== ordem[pos]) throw Error('ordem');
        if (v.decisao === 'recusar') return 'recusada';
        if (v.decisao !== 'aprovar') throw Error('decisão');
        pos++;
    }
    return ordem[pos] || 'servico';
}

function juncao(rodada, esperados, respostas) {
    if (!esperados.length || new Set(esperados).size !== esperados.length) throw Error('ramos');
    const faltam = new Set(esperados);
    for (const r of respostas) {
        if (r.rodada !== rodada || !esperados.includes(r.ramo)) continue;
        if (r.aprovada !== true) return 'revisao';
        faltam.delete(r.ramo);
    }
    return faltam.size ? 'aguardar' : 'liberar';
}

function totalItens(indices, campos) {
    const vistos = new Set();
    let soma = 0;
    for (const i of indices) {
        const id = campos['item___'+i];
        const q = Number(campos['quantidade___'+i]);
        const p = Number(campos['centavos___'+i]);
        if (!id || vistos.has(id) || ![q,p].every(n=>Number.isSafeInteger(n) && n>0))
            throw Error('item');
        vistos.add(id);
        soma += q*p;
        if (!Number.isSafeInteger(soma)) throw Error('total');
    }
    if (!vistos.size) throw Error('vazio');
    return soma;
}

function respostaZoom(atual, resposta) {
    return atual.geracao === resposta.geracao && atual.filial === resposta.filial;
}

function podeBaixar(ator, doc, versao, agora) {
    return Boolean(ator.id && ator.ativo === true && ator.empresa &&
        ator.empresa === doc.empresa && doc.estado === 'liberado' &&
        versao && versao === doc.versao && agora < doc.expira &&
        Array.isArray(doc.leitores) && doc.leitores.includes(ator.id));
}

// Tempos em minutos na mesma escala. Linhas repetidas por proposta devem concordar.
function sla(linhas, corte) {
    const unicas = new Map();
    let concluidas=0, pontuais=0, vencidas=0, semPrazo=0;
    for (const x of linhas) {
        const chave = JSON.stringify([x.empresa,x.solicitacao]);
        const fatos = JSON.stringify([x.inicio,x.prazo,x.fim,x.cancelamento]);
        if (unicas.has(chave)) {
            if (unicas.get(chave) !== fatos) throw Error('divergência');
            continue;
        }
        unicas.set(chave,fatos);
        if (x.inicio>corte || (x.cancelamento!=null && x.cancelamento<=corte)) continue;
        if (x.prazo==null) { semPrazo++; continue; }
        if (x.fim!=null && x.fim<=corte) {
            concluidas++;
            if (x.fim<=x.prazo) pontuais++;
        } else if (x.prazo<corte) vencidas++;
    }
    return {concluidas,pontuais,vencidas,semPrazo,taxa:concluidas?pontuais/concluidas:null};
}

module.exports = {alcada,juncao,totalItens,respostaZoom,podeBaixar,sla};
