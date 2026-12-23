// Modelo local. Contexto e fonte são dependências de servidor simuladas.
function createDataset(fields, constraints, sortFields) {
    var ctx = contextoServidor(), colunas = ['EMPRESA','CODIGO','DESCRICAO'];
    if (!ctx || !ctx.empresa || ctx.consultar !== true) throw Error('ACESSO_NEGADO');
    if ((fields && fields.length) || (sortFields && sortFields.length)) throw Error('CONTRATO_FIXO');
    var filtros={}, ds=DatasetBuilder.newDataset(), i;
    for(i=0;constraints && i<constraints.length;i++) {
        var c=constraints[i], k=String(c.fieldName), v=String(c.initialValue);
        if(!/^(CODIGO|APOS|LIMITE)$/.test(k) || k in filtros ||
           c.initialValue==null || v!==String(c.finalValue) || !/^[A-Z0-9_-]{1,30}$/.test(v)) throw Error('FILTRO_INVALIDO');
        filtros[k]=v;
    }
    if(filtros.LIMITE && !/^([1-9]|[1-4][0-9]|50)$/.test(filtros.LIMITE))throw Error('LIMITE_INVALIDO');
    var limite=Number(filtros.LIMITE||20);
    for(i=0;i<colunas.length;i++)ds.addColumn(colunas[i]);
    var rows=consultaOrdenada(ctx.empresa,filtros,limite);
    if(!rows)throw Error('INDISPONIVEL');
    var last=filtros.APOS||'';
    for(i=0;i<rows.length && i<limite;i++){
        var r=rows[i];
        if(r.EMPRESA!==ctx.empresa || !r.CODIGO || r.CODIGO<=last || (filtros.CODIGO && r.CODIGO!==filtros.CODIGO))throw Error('RESPOSTA_INVALIDA');
        ds.addRow([r.EMPRESA,r.CODIGO,r.DESCRICAO]);
        last=r.CODIGO;
    }
    return ds;
}
