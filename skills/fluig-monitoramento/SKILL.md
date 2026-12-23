---
name: fluig-monitoramento
description: "Investigar incidentes operacionais Fluig, tarefas paradas, filas de serviço, prazos, falhas recorrentes e conciliação de solicitações."
---

# Monitoramento operacional

## Localizar a espera
Registre janela de tempo, fuso, empresa, processo, versão, atividade e última transição. Use identificador de correlação restrito. Compare o histórico com o [Monitoramento de processos da TOTVS](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56867221818643-Fluig-Plataforma-BPM-Monitoramento-de-processos). Separe fila humana sem responsável, temporizador ainda válido, serviço aguardando retorno e integração com resultado incerto.

## Acompanhar e encerrar
Meça idade da pendência mais antiga, entradas e saídas por intervalo, falhas por tentativa e solicitações únicas afetadas. Defina janela, limiar acordado, responsável e condição de normalização. Evite contar cada tentativa como incidente distinto.

Se houver timeout de escrita, procure a referência no ERP e confira a revisão antes de qualquer reprocessamento autorizado. Não registre payloads completos ou credenciais. Entregue linha do tempo, impacto, evidências, hipótese e ação seguinte. Confirme recuperação pela retomada da fila e pela conciliação dos efeitos, inclusive duplicidades.
