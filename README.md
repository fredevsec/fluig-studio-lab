<p align="center">
  <img src="assets/banner.png" alt="fluig-studio-lab. Fluxos de aprovação para testar no navegador e homologar no Fluig Studio" width="100%">
</p>

# fluig-studio-lab

Laboratório de workflows, formulários e integrações para o TOTVS Fluig. Reúne 39 fluxos de aprovação em 12 áreas, com diagrama, formulário e regras de validação. Também traz 27 skills e 5 perfis de agente para apoiar o desenvolvimento, além de uma busca local na documentação.

Os fluxos foram testados localmente com dados fictícios e APIs simuladas. Nenhum foi publicado em um servidor Fluig. Trate cada um como ponto de partida para homologação.

## Comece por aqui

Clone o repositório e abra os protótipos no navegador. Não é preciso servidor.

```powershell
git clone https://github.com/fredevsec/fluig-studio-lab.git
cd fluig-studio-lab
start fluig-knowledge/examples/original-implementations/index.html
```

Escolha uma área, envie uma solicitação, devolva com motivo, corrija e aprove. Os dados ficam só na memória da página.

Para abrir no Eclipse com o plugin do Fluig Studio, use **File > Import > Existing Projects into Workspace** e selecione [Fluig-Luna-38.zip](eclipse-fluig/luna-38/Fluig-Luna-38.zip). O [guia dos projetos](eclipse-fluig/luna-38/README.md) lista o que conferir antes de publicar. Férias é o piloto e fica [em um projeto separado](eclipse-fluig/piloto/projetos/Fluig_ferias/README.md).

## Fluxos disponíveis

| Área | Fluxos |
|---|---|
| Comercial | Cadastro de clientes, CRM, Garantias, Pedidos |
| Compras | Solicitação de compras, Cotação, Aprovação de compras |
| Financeiro | Contas a pagar, Prestação de contas, Reembolsos |
| Fornecedores | Cadastro de fornecedores, Homologação, Avaliação |
| GED | Aprovações documentais, Gestão documental |
| Integrações | Datasul, Protheus, RM, WinThor |
| Jurídico | Aprovação de contratos, Gestão de contratos |
| Logística | Estoque, Expedição, Transporte |
| Portais | Dashboards, Intranets, Portal de clientes, Portal de notas fiscais, Widgets |
| Qualidade | Auditorias, Não conformidades, POPs |
| RH | Admissão, Demissão, Férias, Horas extras |
| TI | Gestão de chamados, Help Desk, Ordens de serviço |

Cada análise tem três saídas. Aprovar segue para a próxima etapa, devolver exige motivo e reinicia a aprovação, recusar encerra o fluxo. A regra recusa que quem abre a solicitação aprove o próprio pedido (testada em simulação, a homologar no servidor), exceto no aceite final de Gestão de chamados e Ordens de serviço. Os fluxos cobrem a decisão das pessoas. Gravação em ERP, publicação no GED e portais externos precisam de implementação própria.

## O que há em cada pasta

| Pasta | Conteúdo |
|---|---|
| [fluxos-studio](fluxos-studio/guia.md) | Geradores e pacotes por área, com `.process`, formulário e ficha |
| [eclipse-fluig](eclipse-fluig/luna-38/README.md) | Projetos prontos para importar no Eclipse e simuladores dos formulários |
| [laboratorio](laboratorio/GUIA.md) | Regras de compras, leitor de `.process`, consultas RM e roteiro de homologação |
| [skills](GUIA-FLUIG.md) | 27 guias por assunto, como BPM, datasets, RM, GED e LGPD |
| [agents](agents/fluig_especialista.toml) | Perfis de especialista, desenvolvedor, integrações, revisor e QA |
| [fluig-knowledge](fluig-knowledge/README.md) | Protótipos, fichas de estudo e inventário das fontes públicas |
| [rag](rag/README.md) | Busca local que combina texto e vetores, sem chamada de API |
| [ferramentas](ferramentas/verificar_publicacao.py) | Verificação antes de publicar e geração do banner |

## Testes

Requer Node.js e Python 3.13. Execute na raiz.

```powershell
node laboratorio/compras.test.js
node laboratorio/fases/teste.js
node laboratorio/fases/cenarios.test.js
node fluig-knowledge/examples/original-implementations/teste.js
node eclipse-fluig/piloto/dataset.test.js
node --test eclipse-fluig/abuso.test.js
python -X utf8 laboratorio/test_processo.py
python -X utf8 laboratorio/testar_dados.py
python -X utf8 ferramentas/test_verificar_publicacao.py
```

Os testes de tela, `eclipse-fluig/piloto/teste.js` e `eclipse-fluig/luna-38/teste.js`, precisam também do Google Chrome e do Playwright.

## Segurança e dados de clientes

Use apenas dados fictícios. O contexto de cada cliente fica em arquivos `*.local.*` e em `rag/cliente/`, ignorados pelo Git. Antes de publicar, adicione os arquivos ao índice e rode o verificador:

```powershell
git add -A
python -X utf8 ferramentas/verificar_publicacao.py
```

Ele lê o que está no índice do Git, inclusive dentro dos ZIPs, e recusa segredos, dados pessoais, caminhos da máquina e arquivos proibidos. Antes do primeiro uso, crie `termos-privados.local.txt` na raiz com um nome de cliente ou identificador por linha. Sem a lista ele recusa, a menos que você passe `--sem-lista`. Nenhuma varredura é completa, então revise também o diff.

Encontrou uma falha de segurança? Use **Security > Report a vulnerability** no GitHub, se estiver habilitado, e não publique dados reais em uma issue.

## O que não acompanha o repositório

- As fontes de terceiros coletadas para estudo. A maior parte não tem licença clara, então só o [inventário com os links](fluig-knowledge/inventory/licenses.md) foi publicado.
- O PDF do Git Mantra, usado pela busca local. O link está no [guia do RAG](rag/README.md).
- O Eclipse, o plugin do Fluig Studio e as bibliotecas da TOTVS.
- O modelo exportado do Studio que o script `fluxos-studio/gerar.py` usa. Os fluxos gerados estão incluídos.

## Marcas e licença

Projeto independente, sem vínculo com a TOTVS. TOTVS, Fluig, Protheus, Datasul, RM e WinThor são marcas de seus titulares.

Distribuído sob a [licença MIT](LICENSE). Você pode usar, alterar e redistribuir, inclusive comercialmente, mantendo o aviso de licença. O material é fornecido sem garantia. A licença não cobre as marcas citadas nem as fontes de terceiros apontadas por link, que seguem os termos de cada autor.
