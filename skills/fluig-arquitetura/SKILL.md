---
name: fluig-arquitetura
description: "Desenhar soluções Fluig com múltiplos componentes ou clientes, escolher fontes de verdade e documentar responsabilidades, contratos e recuperação."
---

# Arquitetura de soluções

## Delimitar responsabilidades
Escolha uma transação representativa. Desenhe a sequência do ator ao formulário, evento, dataset ou serviço, ERP e retorno. Para cada dado registre origem oficial, chave, versão, quem pode alterar e onde a regra é validada. Distinga dado consultado ao vivo de valor congelado na aprovação. Separe anexos de trabalho da versão oficial no GED.

## Definir falhas e isolamento
Modele ERP confirmado com publicação documental pendente. Persista vínculo e estado de cada etapa para retomar apenas a etapa faltante. Defina chave por empresa, operação, solicitação e revisão, além de controle concorrente. Separe rejeição, falha temporária e resultado desconhecido.

Para múltiplos clientes, mapeie limites de armazenamento, credenciais, índices, cache e suporte. Isole configurações específicas do núcleo reutilizável. Entregue desenho, contratos, sequência de implantação e decisões em aberto. Compare alternativas por custo operacional, manutenção, compatibilidade e impacto de falha. Identifique premissas a provar antes de escolher.
