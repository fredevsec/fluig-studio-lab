// Piloto. Configurar no servidor os vínculos confirmados pelo RH antes do envio.
// Para produção substituir o mapa por consulta parametrizada da identidade autenticada.
function vinculosConfirmados(usuario) {
    var mapa = [
        // Exemplo de formato, sem cadastros ativos
        // {usuario:"USUARIO_TESTE",coligada:"1",chapa:"000123"}
    ];
    var lista=[];
    for(var i=0;i<mapa.length;i++)if(mapa[i].usuario===usuario)lista.push(mapa[i]);
    return lista;
}
function createDataset(fields,constraints,sortFields) {
    var ds=DatasetBuilder.newDataset();
    var names=["USUARIO_FLUIG","FUNCIONARIO","CHAPA","CODCOLIGADA","FILIAL"];
    for(var i=0;i<names.length;i++)ds.addColumn(names[i]);
    var id=String(getValue("WKUser")||"");
    if(!id||!constraints||constraints.length!==1)return ds;
    var c=constraints[0];
    if(String(c.fieldName)!=="USUARIO_FLUIG"||String(c.initialValue)!==id||String(c.finalValue)!==id)return ds;
    var vinculos=vinculosConfirmados(id);
    function filtro(k,v){return DatasetFactory.createConstraint(k,v,v,ConstraintType.MUST);}
    for(var j=0;j<vinculos.length;j++){
        var v=vinculos[j];
        if(!v.coligada||!v.chapa)continue;
        var rm=DatasetFactory.getDataset("ds_ERP_Vinculo_Exemplo",null,
            [filtro("CODCOLIGADA",v.coligada),filtro("CHAPA",v.chapa)],null);
        if(!rm)throw "Falha na consulta de vínculo.";
        for(var n=0;n<Number(rm.rowsCount);n++){
            if(String(rm.getValue(n,"CHAPA"))!==v.chapa||String(rm.getValue(n,"CODCOLIGADA"))!==v.coligada)continue;
            ds.addRow([id,String(rm.getValue(n,"FUNCIONARIO")||""),v.chapa,v.coligada,String(rm.getValue(n,"FILIAL")||"")]);
        }
    }
    return ds;
}
