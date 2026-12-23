# RH • Férias

[Abrir simulação](../../index.html#rh/ferias) · [Contrato local](projeto.json)

Planejar ausência. Estimativa inicial de 9 a 18 dias de desenvolvimento.

## Usuários e fluxo proposto

Solicitante → Gestor → RH → Período registrado

## Entradas obrigatórias

- Nome — texto
- Chapa — texto
- E-mail — texto
- Filial — texto
- Início — data
- Fim — data
- Substituto — texto

## Regras e aceite

Usar dados sintéticos pré-carregados e validar ordem das datas. Em produção resolver vínculo no servidor. Enviar o exemplo, aprovar em cada etapa e verificar a saída “Período registrado” ou o cálculo correspondente. Devolver com motivo deve preservar valores para correção. Recusar deve encerrar sem produzir saída. Repetir com o primeiro campo vazio deve bloquear o envio.

## Limites e integração futura

O motor simula o retorno em memória com o contrato do projeto. Sem autenticação, persistência, anexos ou chamadas reais. Antes de publicar, validar permissão por papel e unidade no servidor, limitar dados ao necessário e conciliar a chave da solicitação antes de repetir uma gravação. Confirmar regras e contratos com o responsável. Objetivo de negócio e estimativas são hipóteses.

Referências temáticas ou estruturais para estudo • [R12](../../../../knowledge/fichas/R12.md) · [R15](../../../../knowledge/fichas/R15.md)
