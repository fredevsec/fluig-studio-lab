-- Exemplos de leitura para homologação. Validar aliases, parâmetros e escopo no RM.
-- Vínculo autorizado. Preservar CHAPA como texto.
SELECT f.CODCOLIGADA, f.CHAPA, f.NOME AS FUNCIONARIO, p.EMAIL
FROM PFUNC f LEFT JOIN PPESSOA p ON p.CODIGO = f.CODPESSOA
WHERE f.CODCOLIGADA = :COLIGADA AND f.CHAPA = :CHAPA;

-- Identificação do parceiro de um lançamento. Não determina saldo ou direção.
SELECT l.CODCOLIGADA, l.IDLAN, l.CODCOLCFO, l.CODCFO, c.NOME AS PARCEIRO
FROM FLAN l LEFT JOIN FCFO c
 ON c.CODCFO = l.CODCFO AND c.CODCOLIGADA = l.CODCOLCFO
WHERE l.CODCOLIGADA = :COLIGADA AND l.IDLAN = :IDLAN;

-- Uma linha por item, inclusive quando um produto se repete.
SELECT m.CODCOLIGADA, m.IDMOV, i.NSEQITMMOV, i.IDPRD, i.QUANTIDADE
FROM TMOV m JOIN TITMMOV i
 ON i.IDMOV = m.IDMOV AND i.CODCOLIGADA = m.CODCOLIGADA
WHERE m.CODCOLIGADA = :COLIGADA AND m.IDMOV = :IDMOV
ORDER BY i.NSEQITMMOV;
