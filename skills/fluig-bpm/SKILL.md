---
name: fluig-bpm
description: "Modelar ou corrigir workflows Fluig, arquivos .process, hAPI, atribuições, alçadas e atividades de serviço."
---

# BPM e eventos

Extraia do diagrama a versão e os IDs reais. Sem exportação entregue uma especificação textual ou Mermaid com IDs simbólicos. Não invente XML importável. Para cada atividade mapeie responsável, evento, dados lidos, decisão, destino, prazo e saída de erro. Diferencie tarefa de usuário, decisão automática, temporizador e serviço.

Use hAPI no contexto dos eventos de processo. Confira assinatura e momento do evento na versão instalada. Valide antes da transição, execute efeitos externos em serviço recuperável. Verifique se o editor admite captura de erro. Se indisponível, desenhe rota explícita de tratamento. Separe falha de negócio, indisponibilidade e resultado desconhecido.

Para alçadas, congele a versão da política e o valor avaliado. Determine próximo nível pendente por ordem, registre ator e decisão e evite avanço sem regra ou responsável. Na devolução defina quais aprovações perdem validade. Simule última faixa, lacuna, empate, ausência de gestor, cancelamento e retorno. Em tarefas paralelas identifique a instância correta. Nunca derive sequência de movimentação pelo ID do bloco.

Para diagrama e eventos, consulte os [exemplos analisados](references/pratica-bpm.md). Confira a versão e os parâmetros do cliente antes de adaptar.

## Fontes para conferir a versão alvo

- [hAPI](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27663324726935-Fluig-Plataforma-BPM-hAPI)
- [Movimentar tarefa via API](https://centraldeatendimento.totvs.com/hc/pt-br/articles/27662239111191-Fluig-Plataforma-BPM-Movimentar-tarefa-via-API)
- [Monitoramento de processos](https://centraldeatendimento.totvs.com/hc/pt-br/articles/56867221818643-Fluig-Plataforma-BPM-Monitoramento-de-processos)
