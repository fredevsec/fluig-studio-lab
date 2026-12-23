const projetos = [
  {
    "id": "financeiro/contas-a-pagar",
    "nome": "Contas a pagar",
    "categoria": "Financeiro",
    "problema": "Evitar títulos duplicados",
    "campos": [
      {
        "nome": "Título",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Valor",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      },
      {
        "nome": "Vencimento",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Fiscal",
      "Financeiro",
      "Tesouraria"
    ],
    "saida": "Título liberado",
    "fontes": [
      "C07",
      "R15"
    ],
    "exemplo": {
      "Título": "Título DEMO-1",
      "Valor": "4",
      "Vencimento": "2027-02-03"
    }
  },
  {
    "id": "financeiro/reembolsos",
    "nome": "Reembolsos",
    "categoria": "Financeiro",
    "problema": "Conferir despesas individuais",
    "campos": [
      {
        "nome": "Despesa",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Valor",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      },
      {
        "nome": "Comprovante",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Gestor",
      "Financeiro"
    ],
    "saida": "Reembolso validado",
    "fontes": [
      "R12",
      "M03"
    ],
    "exemplo": {
      "Despesa": "Despesa DEMO-1",
      "Valor": "4",
      "Comprovante": "Comprovante DEMO-3"
    }
  },
  {
    "id": "financeiro/prestacao-de-contas",
    "nome": "Prestação de contas",
    "categoria": "Financeiro",
    "problema": "Apurar saldo do adiantamento",
    "campos": [
      {
        "nome": "Viagem",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Adiantamento",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      },
      {
        "nome": "Gasto",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      }
    ],
    "papeis": [
      "Gestor",
      "Controladoria"
    ],
    "saida": "Saldo para acerto",
    "fontes": [
      "M03",
      "R12"
    ],
    "exemplo": {
      "Viagem": "Viagem DEMO-1",
      "Adiantamento": "250",
      "Gasto": "6"
    }
  },
  {
    "id": "compras/solicitacao-de-compras",
    "nome": "Solicitação de compras",
    "categoria": "Compras",
    "problema": "Justificar necessidade por centro de custo",
    "campos": [
      {
        "nome": "Produto",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Quantidade",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Centro de custo",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Justificativa",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Gestor",
      "Compras"
    ],
    "saida": "Requisição liberada",
    "fontes": [
      "R03",
      "R15",
      "R18"
    ],
    "exemplo": {
      "Produto": "Produto DEMO-1",
      "Quantidade": "4",
      "Centro de custo": "Centro de custo DEMO-3",
      "Justificativa": "Justificativa DEMO-4"
    }
  },
  {
    "id": "compras/cotacao",
    "nome": "Cotação",
    "categoria": "Compras",
    "problema": "Comparar ofertas equivalentes por item",
    "campos": [
      {
        "nome": "Item",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Quantidade",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Fornecedor A",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Unitário A",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      },
      {
        "nome": "Fornecedor B",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Unitário B",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      }
    ],
    "papeis": [
      "Comprador",
      "Analista"
    ],
    "saida": "Menor total por item",
    "fontes": [
      "R03"
    ],
    "exemplo": {
      "Item": "Item DEMO-1",
      "Quantidade": "4",
      "Fornecedor A": "Fornecedor A DEMO-3",
      "Unitário A": "8",
      "Fornecedor B": "Fornecedor B DEMO-5",
      "Unitário B": "12"
    }
  },
  {
    "id": "compras/aprovacao-de-compras",
    "nome": "Aprovação de compras",
    "categoria": "Compras",
    "problema": "Registrar decisão de compra",
    "campos": [
      {
        "nome": "Requisição",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Proposta",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Total",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      },
      {
        "nome": "ERP",
        "tipo": "text",
        "marca": "",
        "opcoes": [
          "RM",
          "Protheus"
        ]
      }
    ],
    "papeis": [
      "Gestor",
      "Diretoria",
      "Compras"
    ],
    "saida": "Pedido simulado",
    "fontes": [
      "R15",
      "R16",
      "R18"
    ],
    "exemplo": {
      "Requisição": "Requisição DEMO-1",
      "Proposta": "Proposta DEMO-2",
      "Total": "6",
      "ERP": "RM"
    }
  },
  {
    "id": "rh/admissao",
    "nome": "Admissão",
    "categoria": "RH",
    "problema": "Coordenar integração do colaborador",
    "campos": [
      {
        "nome": "Candidato fictício",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Cargo",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Início",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Gestor",
      "RH",
      "TI"
    ],
    "saida": "Admissão preparada",
    "fontes": [
      "R12",
      "C13"
    ],
    "exemplo": {
      "Candidato fictício": "Candidato fictício DEMO-1",
      "Cargo": "Cargo DEMO-2",
      "Início": "2027-02-03"
    }
  },
  {
    "id": "rh/demissao",
    "nome": "Demissão",
    "categoria": "RH",
    "problema": "Coordenar baixa de vínculo",
    "campos": [
      {
        "nome": "Matrícula",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Saída",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      },
      {
        "nome": "Unidade",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "RH",
      "TI",
      "Patrimônio"
    ],
    "saida": "Desligamento conferido",
    "fontes": [
      "C08"
    ],
    "exemplo": {
      "Matrícula": "Matrícula DEMO-1",
      "Saída": "2027-02-02",
      "Unidade": "Unidade DEMO-3"
    }
  },
  {
    "id": "rh/ferias",
    "nome": "Férias",
    "categoria": "RH",
    "problema": "Planejar ausência",
    "campos": [
      {
        "nome": "Nome",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Chapa",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "E-mail",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Filial",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Início",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      },
      {
        "nome": "Fim",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      },
      {
        "nome": "Substituto",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Gestor",
      "RH"
    ],
    "saida": "Período registrado",
    "fontes": [
      "R12",
      "R15"
    ],
    "exemplo": {
      "Nome": "Pessoa Exemplo",
      "Chapa": "0007",
      "E-mail": "teste@example.invalid",
      "Filial": "F01",
      "Início": "2027-02-05",
      "Fim": "2027-02-06",
      "Substituto": "Substituto DEMO-7"
    }
  },
  {
    "id": "rh/horas-extras",
    "nome": "Horas extras",
    "categoria": "RH",
    "problema": "Autorizar jornada adicional",
    "campos": [
      {
        "nome": "Data",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      },
      {
        "nome": "Horas",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Motivo",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Gestor",
      "RH"
    ],
    "saida": "Horas autorizadas",
    "fontes": [
      "C04"
    ],
    "exemplo": {
      "Data": "2027-02-01",
      "Horas": "4",
      "Motivo": "Motivo DEMO-3"
    }
  },
  {
    "id": "comercial/cadastro-de-clientes",
    "nome": "Cadastro de clientes",
    "categoria": "Comercial",
    "problema": "Evitar cadastros conflitantes",
    "campos": [
      {
        "nome": "Código",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Empresa",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Segmento",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Comercial",
      "Fiscal"
    ],
    "saida": "Cliente validado",
    "fontes": [
      "R06",
      "C01"
    ],
    "exemplo": {
      "Código": "Código DEMO-1",
      "Empresa": "Empresa DEMO-2",
      "Segmento": "Segmento DEMO-3"
    }
  },
  {
    "id": "comercial/pedidos",
    "nome": "Pedidos",
    "categoria": "Comercial",
    "problema": "Conferir condições de venda",
    "campos": [
      {
        "nome": "Cliente",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Produto",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Quantidade",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Preço",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      }
    ],
    "papeis": [
      "Comercial",
      "Crédito",
      "Expedição"
    ],
    "saida": "Pedido liberado",
    "fontes": [
      "R09"
    ],
    "exemplo": {
      "Cliente": "Cliente DEMO-1",
      "Produto": "Produto DEMO-2",
      "Quantidade": "6",
      "Preço": "8"
    }
  },
  {
    "id": "comercial/crm",
    "nome": "CRM",
    "categoria": "Comercial",
    "problema": "Acompanhar oportunidades",
    "campos": [
      {
        "nome": "Oportunidade",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Conta",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Receita prevista",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      },
      {
        "nome": "Próximo contato",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Vendedor",
      "Gestor comercial"
    ],
    "saida": "Oportunidade qualificada",
    "fontes": [
      "C14",
      "C19"
    ],
    "exemplo": {
      "Oportunidade": "Oportunidade DEMO-1",
      "Conta": "Conta DEMO-2",
      "Receita prevista": "6",
      "Próximo contato": "2027-02-04"
    }
  },
  {
    "id": "fornecedores/cadastro-de-fornecedores",
    "nome": "Cadastro de fornecedores",
    "categoria": "Fornecedores",
    "problema": "Consolidar identificação do parceiro",
    "campos": [
      {
        "nome": "Código",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Empresa",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Categoria",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Fiscal",
      "Contabilidade"
    ],
    "saida": "Fornecedor cadastrado",
    "fontes": [
      "C05"
    ],
    "exemplo": {
      "Código": "Código DEMO-1",
      "Empresa": "Empresa DEMO-2",
      "Categoria": "Categoria DEMO-3"
    }
  },
  {
    "id": "fornecedores/homologacao",
    "nome": "Homologação",
    "categoria": "Fornecedores",
    "problema": "Verificar documentação vigente",
    "campos": [
      {
        "nome": "Fornecedor",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Documento",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Validade",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      },
      {
        "nome": "Análise",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Qualidade",
      "Compras"
    ],
    "saida": "Fornecedor habilitado",
    "fontes": [
      "C05"
    ],
    "exemplo": {
      "Fornecedor": "Fornecedor DEMO-1",
      "Documento": "Documento DEMO-2",
      "Validade": "2027-12-31",
      "Análise": "2027-02-04"
    }
  },
  {
    "id": "fornecedores/avaliacao",
    "nome": "Avaliação",
    "categoria": "Fornecedores",
    "problema": "Registrar desempenho por entrega",
    "campos": [
      {
        "nome": "Fornecedor",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Entrega",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Nota",
        "tipo": "number",
        "marca": "%",
        "opcoes": null
      },
      {
        "nome": "Parecer",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Recebimento",
      "Qualidade"
    ],
    "saida": "Avaliação publicada",
    "fontes": [
      "C05",
      "C09"
    ],
    "exemplo": {
      "Fornecedor": "Fornecedor DEMO-1",
      "Entrega": "Entrega DEMO-2",
      "Nota": "6",
      "Parecer": "Parecer DEMO-4"
    }
  },
  {
    "id": "qualidade/nao-conformidades",
    "nome": "Não conformidades",
    "categoria": "Qualidade",
    "problema": "Tratar desvio e verificar eficácia",
    "campos": [
      {
        "nome": "Desvio",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Causa",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Ação corretiva",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Prazo",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Responsável",
      "Qualidade"
    ],
    "saida": "Desvio tratado",
    "fontes": [
      "C09",
      "R12"
    ],
    "exemplo": {
      "Desvio": "Desvio DEMO-1",
      "Causa": "Causa DEMO-2",
      "Ação corretiva": "Ação corretiva DEMO-3",
      "Prazo": "2027-02-04"
    }
  },
  {
    "id": "qualidade/pops",
    "nome": "POPs",
    "categoria": "Qualidade",
    "problema": "Controlar revisão de procedimentos",
    "campos": [
      {
        "nome": "Procedimento",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Revisão",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Alteração",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Revisor",
      "Qualidade"
    ],
    "saida": "Revisão vigente",
    "fontes": [
      "C02"
    ],
    "exemplo": {
      "Procedimento": "Procedimento DEMO-1",
      "Revisão": "4",
      "Alteração": "Alteração DEMO-3"
    }
  },
  {
    "id": "qualidade/auditorias",
    "nome": "Auditorias",
    "categoria": "Qualidade",
    "problema": "Acompanhar evidências de controle",
    "campos": [
      {
        "nome": "Área",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Controle",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Evidência",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Data",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Auditor",
      "Gestor"
    ],
    "saida": "Relatório concluído",
    "fontes": [
      "C09"
    ],
    "exemplo": {
      "Área": "Área DEMO-1",
      "Controle": "Controle DEMO-2",
      "Evidência": "Evidência DEMO-3",
      "Data": "2027-02-04"
    }
  },
  {
    "id": "logistica/estoque",
    "nome": "Estoque",
    "categoria": "Logística",
    "problema": "Controlar saída de material",
    "campos": [
      {
        "nome": "Item",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Armazém",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Saldo",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Retirada",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      }
    ],
    "papeis": [
      "Almoxarife",
      "Supervisor"
    ],
    "saida": "Novo saldo",
    "fontes": [
      "R04",
      "C20"
    ],
    "exemplo": {
      "Item": "Item DEMO-1",
      "Armazém": "Armazém DEMO-2",
      "Saldo": "30",
      "Retirada": "8"
    }
  },
  {
    "id": "logistica/expedicao",
    "nome": "Expedição",
    "categoria": "Logística",
    "problema": "Agendar carregamento",
    "campos": [
      {
        "nome": "Pedido",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Doca",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Volumes",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Data",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Separação",
      "Conferência"
    ],
    "saida": "Carga liberada",
    "fontes": [
      "C10",
      "C03"
    ],
    "exemplo": {
      "Pedido": "Pedido DEMO-1",
      "Doca": "Doca DEMO-2",
      "Volumes": "6",
      "Data": "2027-02-04"
    }
  },
  {
    "id": "logistica/transporte",
    "nome": "Transporte",
    "categoria": "Logística",
    "problema": "Acompanhar entrega",
    "campos": [
      {
        "nome": "Carga",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Origem",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Destino",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Previsão",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Transportadora",
      "Recebedor"
    ],
    "saida": "Entrega confirmada",
    "fontes": [
      "C03"
    ],
    "exemplo": {
      "Carga": "Carga DEMO-1",
      "Origem": "Origem DEMO-2",
      "Destino": "Destino DEMO-3",
      "Previsão": "2027-02-04"
    }
  },
  {
    "id": "juridico/gestao-de-contratos",
    "nome": "Gestão de contratos",
    "categoria": "Jurídico",
    "problema": "Controlar vigência",
    "campos": [
      {
        "nome": "Contrato",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Parte",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Início",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      },
      {
        "nome": "Fim",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Jurídico",
      "Gestor"
    ],
    "saida": "Vigência cadastrada",
    "fontes": [
      "C12",
      "R12"
    ],
    "exemplo": {
      "Contrato": "Contrato DEMO-1",
      "Parte": "Parte DEMO-2",
      "Início": "2027-02-03",
      "Fim": "2027-02-04"
    }
  },
  {
    "id": "juridico/aprovacao-de-contratos",
    "nome": "Aprovação de contratos",
    "categoria": "Jurídico",
    "problema": "Formalizar aceite de minuta",
    "campos": [
      {
        "nome": "Contrato",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Versão",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Objeto",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Valor",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      }
    ],
    "papeis": [
      "Jurídico",
      "Diretoria"
    ],
    "saida": "Minuta aprovada",
    "fontes": [
      "C12",
      "R12"
    ],
    "exemplo": {
      "Contrato": "Contrato DEMO-1",
      "Versão": "4",
      "Objeto": "Objeto DEMO-3",
      "Valor": "8"
    }
  },
  {
    "id": "ti/help-desk",
    "nome": "Help Desk",
    "categoria": "TI",
    "problema": "Classificar solicitação de suporte",
    "campos": [
      {
        "nome": "Serviço",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Sintoma",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Impacto",
        "tipo": "text",
        "marca": "",
        "opcoes": [
          "Baixo",
          "Médio",
          "Alto"
        ]
      }
    ],
    "papeis": [
      "Suporte",
      "Especialista"
    ],
    "saida": "Atendimento encaminhado",
    "fontes": [
      "R10"
    ],
    "exemplo": {
      "Serviço": "Serviço DEMO-1",
      "Sintoma": "Sintoma DEMO-2",
      "Impacto": "Baixo"
    }
  },
  {
    "id": "ti/gestao-de-chamados",
    "nome": "Gestão de chamados",
    "categoria": "TI",
    "problema": "Verificar solução entregue",
    "campos": [
      {
        "nome": "Chamado",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Equipe",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Solução",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Técnico",
      "Solicitante"
    ],
    "saida": "Chamado encerrado",
    "fontes": [
      "R10",
      "C21"
    ],
    "exemplo": {
      "Chamado": "Chamado DEMO-1",
      "Equipe": "Equipe DEMO-2",
      "Solução": "Solução DEMO-3"
    }
  },
  {
    "id": "ged/gestao-documental",
    "nome": "Gestão documental",
    "categoria": "GED",
    "problema": "Classificar documento e controlar acesso",
    "campos": [
      {
        "nome": "Documento",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Pasta",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Versão",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Acesso",
        "tipo": "text",
        "marca": "",
        "opcoes": [
          "Equipe",
          "Restrito"
        ]
      }
    ],
    "papeis": [
      "Arquivista",
      "Gestor"
    ],
    "saida": "Documento classificado",
    "fontes": [
      "C12",
      "C15"
    ],
    "exemplo": {
      "Documento": "Documento DEMO-1",
      "Pasta": "Pasta DEMO-2",
      "Versão": "6",
      "Acesso": "Equipe"
    }
  },
  {
    "id": "ged/aprovacoes-documentais",
    "nome": "Aprovações documentais",
    "categoria": "GED",
    "problema": "Confirmar revisão para publicação",
    "campos": [
      {
        "nome": "Documento",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Revisão",
        "tipo": "number",
        "marca": "#",
        "opcoes": null
      },
      {
        "nome": "Parecer",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Revisor",
      "Publicador"
    ],
    "saida": "Publicação autorizada",
    "fontes": [
      "C02"
    ],
    "exemplo": {
      "Documento": "Documento DEMO-1",
      "Revisão": "4",
      "Parecer": "Parecer DEMO-3"
    }
  },
  {
    "id": "integracoes/protheus",
    "nome": "Protheus",
    "categoria": "Integrações",
    "problema": "Consultar centro de custo",
    "campos": [
      {
        "nome": "Empresa",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Filial",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Centro de custo",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Integração",
      "Conferência"
    ],
    "saida": "Centro de custo localizado",
    "fontes": [
      "R04",
      "R18"
    ],
    "exemplo": {
      "Empresa": "Empresa DEMO-1",
      "Filial": "F01",
      "Centro de custo": "Centro de custo DEMO-3"
    }
  },
  {
    "id": "integracoes/rm",
    "nome": "RM",
    "categoria": "Integrações",
    "problema": "Conferir movimento de compra",
    "campos": [
      {
        "nome": "Coligada",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Filial",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Referência",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Total",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      }
    ],
    "papeis": [
      "Integração",
      "Conferência"
    ],
    "saida": "Movimento conciliado",
    "fontes": [
      "R15",
      "R16"
    ],
    "exemplo": {
      "Coligada": "Coligada DEMO-1",
      "Filial": "F01",
      "Referência": "Referência DEMO-3",
      "Total": "8"
    }
  },
  {
    "id": "integracoes/datasul",
    "nome": "Datasul",
    "categoria": "Integrações",
    "problema": "Simular avaliação de experiência",
    "campos": [
      {
        "nome": "Unidade",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Vínculo",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Nota",
        "tipo": "number",
        "marca": "%",
        "opcoes": null
      }
    ],
    "papeis": [
      "RH",
      "Integração"
    ],
    "saida": "Avaliação conciliada",
    "fontes": [
      "C06"
    ],
    "exemplo": {
      "Unidade": "Unidade DEMO-1",
      "Vínculo": "Vínculo DEMO-2",
      "Nota": "6"
    }
  },
  {
    "id": "integracoes/winthor",
    "nome": "WinThor",
    "categoria": "Integrações",
    "problema": "Simular envio de título",
    "campos": [
      {
        "nome": "Loja",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Título",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Valor",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      }
    ],
    "papeis": [
      "Financeiro",
      "Integração"
    ],
    "saida": "Título conciliado",
    "fontes": [
      "C07"
    ],
    "exemplo": {
      "Loja": "Loja DEMO-1",
      "Título": "Título DEMO-2",
      "Valor": "6"
    }
  },
  {
    "id": "portais/widgets",
    "nome": "Widgets",
    "categoria": "Portais",
    "problema": "Planejar componente por público",
    "campos": [
      {
        "nome": "Componente",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Público",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Fonte",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Editor",
      "Administrador"
    ],
    "saida": "Widget revisado",
    "fontes": [
      "R05",
      "R08"
    ],
    "exemplo": {
      "Componente": "Componente DEMO-1",
      "Público": "Público DEMO-2",
      "Fonte": "Fonte DEMO-3"
    }
  },
  {
    "id": "portais/dashboards",
    "nome": "Dashboards",
    "categoria": "Portais",
    "problema": "Medir indicadores por período",
    "campos": [
      {
        "nome": "Indicador",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Período",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Realizado",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      },
      {
        "nome": "Meta",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      }
    ],
    "papeis": [
      "Analista",
      "Gestor"
    ],
    "saida": "Atingimento da meta",
    "fontes": [
      "R14"
    ],
    "exemplo": {
      "Indicador": "Indicador DEMO-1",
      "Período": "Período DEMO-2",
      "Realizado": "6",
      "Meta": "200"
    }
  },
  {
    "id": "portais/intranets",
    "nome": "Intranets",
    "categoria": "Portais",
    "problema": "Revisar comunicado interno",
    "campos": [
      {
        "nome": "Título",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Público",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Texto",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Publicação",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Comunicação",
      "Editor"
    ],
    "saida": "Comunicado liberado",
    "fontes": [
      "C17",
      "R11"
    ],
    "exemplo": {
      "Título": "Título DEMO-1",
      "Público": "Público DEMO-2",
      "Texto": "Texto DEMO-3",
      "Publicação": "2027-02-04"
    }
  },
  {
    "id": "portais/portal-de-clientes",
    "nome": "Portal de clientes",
    "categoria": "Portais",
    "problema": "Acompanhar pedido da conta",
    "campos": [
      {
        "nome": "Cliente",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Pedido",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Consulta",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      }
    ],
    "papeis": [
      "Atendimento",
      "Comercial"
    ],
    "saida": "Posição do pedido",
    "fontes": [
      "C01",
      "R07"
    ],
    "exemplo": {
      "Cliente": "Cliente DEMO-1",
      "Pedido": "Pedido DEMO-2",
      "Consulta": "Consulta DEMO-3"
    }
  },
  {
    "id": "portais/portal-de-notas-fiscais",
    "nome": "Portal de notas fiscais",
    "categoria": "Portais",
    "problema": "Conferir nota enviada",
    "campos": [
      {
        "nome": "Fornecedor",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Número",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Série",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Valor",
        "tipo": "number",
        "marca": "$",
        "opcoes": null
      }
    ],
    "papeis": [
      "Fiscal",
      "Financeiro"
    ],
    "saida": "Nota recebida",
    "fontes": [
      "M01",
      "M02"
    ],
    "exemplo": {
      "Fornecedor": "Fornecedor DEMO-1",
      "Número": "Número DEMO-2",
      "Série": "Série DEMO-3",
      "Valor": "8"
    }
  },
  {
    "id": "comercial/garantias",
    "nome": "Garantias",
    "categoria": "Comercial",
    "problema": "Conferir elegibilidade de peça",
    "campos": [
      {
        "nome": "Peça",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Série",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Ocorrência",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      },
      {
        "nome": "Validade",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Técnico",
      "Comercial"
    ],
    "saida": "Garantia aceita",
    "fontes": [
      "C06"
    ],
    "exemplo": {
      "Peça": "Peça DEMO-1",
      "Série": "Série DEMO-2",
      "Ocorrência": "2027-02-03",
      "Validade": "2027-12-31"
    }
  },
  {
    "id": "ti/ordens-de-servico",
    "nome": "Ordens de serviço",
    "categoria": "TI",
    "problema": "Acompanhar execução técnica",
    "campos": [
      {
        "nome": "Equipamento",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Serviço",
        "tipo": "text",
        "marca": "",
        "opcoes": null
      },
      {
        "nome": "Prazo",
        "tipo": "date",
        "marca": "@",
        "opcoes": null
      }
    ],
    "papeis": [
      "Planejador",
      "Técnico",
      "Solicitante"
    ],
    "saida": "Serviço aceito",
    "fontes": [
      "P01",
      "R10"
    ],
    "exemplo": {
      "Equipamento": "Equipamento DEMO-1",
      "Serviço": "Serviço DEMO-2",
      "Prazo": "2027-02-03"
    }
  }
];
if(typeof module!=="undefined")module.exports=projetos;
