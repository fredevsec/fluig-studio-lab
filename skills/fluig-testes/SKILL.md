---
name: fluig-testes
description: "Criar e executar testes locais de regressão para regras Fluig, scripts de formulário, eventos BPM, datasets e falhas simuladas de integração."
---

# Testes automatizados

## Isolar os contextos
Localize o executor de testes existente. Separe JS de navegador, scripts do servidor e regras puras. Simule apenas as chamadas usadas de form, getValue, hAPI e DatasetFactory. Faça o simulador falhar diante de método inesperado. Diferencie values no cliente e rowsCount com getValue no servidor. Preserve os scripts exportáveis sem importar bibliotecas do executor local.

## Verificar efeitos
Para uma regressão, reproduza primeiro a falha. Confira retorno, campos persistidos, próximo destino e quantidade de efeitos externos. Inclua rascunho sem integração, aprovação no limite e um centavo acima, linhas 1 e 3, resposta de zoom tardia e recusa sem justificativa. Adapte à regra recebida.

Para timeout após aceite simule o ERP com registro persistido antes da falha. Repita a operação e confira um único registro. Reinicie o consumidor para verificar se o resultado depende da memória. Informe comandos, casos aprovados e falhos, simulações usadas e dependências que exigem HML. Não trate leitura XML como execução do motor BPM.
