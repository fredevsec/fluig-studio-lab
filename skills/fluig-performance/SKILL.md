---
name: fluig-performance
description: "Diagnosticar lentidão no Fluig, separar custos do navegador, dataset e ERP e planejar medições de volume e concorrência em ambiente de teste."
---

# Desempenho e capacidade

## Decompor o tempo
Escolha uma ação reproduzível. Meça do clique até a tela utilizável. Registre build, tamanho da massa, número de chamadas, bytes, erros, aquecimento e tempo por camada com correlação sem dados pessoais. Diferencie espera de rede, serviço externo, transformação de linhas e renderização. Chamadas paralelas podem se sobrepor.

## Comparar mudanças
Se houver uma consulta por linha pai-filho, avalie consulta em lote com filtros autorizados. Para zoom, compare paginação estável e descarte de respostas obsoletas. Em cache, separe empresa, escopo de acesso e versão, defina invalidação e teste troca de perfil.

Compare antes e depois com mesma massa, distribuição de tempos, mediana, p95, taxa de erro e quantidade de amostras. Confira se os resultados funcionais são iguais. Para carga use apenas ambiente autorizado com limites pactuados e critérios de interrupção. Informe os limites da amostra em vez de prometer capacidade a partir de uma execução.
