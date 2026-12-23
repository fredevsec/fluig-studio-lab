---
name: fluig-sql
description: "Desenhar, revisar e testar consultas SQL de leitura para datasets e consultas cadastradas nos ERPs TOTVS, incluindo cardinalidade e portabilidade."
---

# SQL para datasets

## Contrato de leitura
Determine SGBD, versão, executor da consulta, sintaxe de parâmetros e dicionário do módulo. Defina a unidade de cada linha e a chave completa, inclusive empresa e filial quando aplicáveis. Separe parâmetros autorizados no servidor dos filtros de tela. Mapeie colunas de ordenação a uma lista fixa. Não receba texto SQL do navegador.

## Diagnóstico de duplicidade
Compare contagens por chave antes e depois de cada junção. Um pedido com dois itens e três pagamentos pode gerar seis linhas. Para uma linha por pedido, agregue itens e pagamentos separadamente pelas chaves completas e só depois una os resultados. Verifique se filtros em tabelas opcionais preservam pais sem filhos. Evite mascarar erro de cardinalidade com DISTINCT.

Entregue consulta parametrizada, mapa de parâmetros e colunas com tipos, nulabilidade e origem. Teste duas empresas com o mesmo código, zeros iniciais, limites de datas, nulos e páginas consecutivas com desempate único. Identifique hipóteses de esquema. Compare planos apenas em ambiente autorizado. Para gravação, valide o contrato de serviço do ERP.

[OWASP • consultas parametrizadas](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
