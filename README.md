# DataTrust — Consolidador e Validador de Relatórios

Aplicação web em Python que transforma vários relatórios de vendas inconsistentes
em uma base única, validada e rastreável. O projeto automatiza um processo que vai
além de tabelas dinâmicas: leitura de layouts diferentes, regras de qualidade,
separação de rejeições, detecção de anomalias e auditoria por arquivo.

**[Acessar demonstração online](https://datatrust-relatorios.streamlit.app/)**

![Tela inicial da aplicação](docs/images/capa.png)

## Demonstração

A aplicação inclui três relatórios fictícios propositalmente inconsistentes.
Clique em **Carregar demonstração** para executar o fluxo completo sem preparar
arquivos. O resultado mostra indicadores de qualidade, comparações mensais,
produtos, rejeições e rastreabilidade.

![Painel de resultados](docs/images/dashboard.png)

## Problema resolvido

Relatórios recebidos de filiais e fornecedores frequentemente apresentam:

- cabeçalhos diferentes para o mesmo campo;
- datas brasileiras e internacionais misturadas;
- moedas formatadas de maneiras distintas;
- campos obrigatórios vazios;
- quantidades ou preços inválidos;
- registros duplicados;
- ausência de rastreabilidade sobre a origem dos erros.

O DataTrust padroniza esses arquivos e produz uma saída auditável sem alterar os
arquivos originais.

## Principais funcionalidades

- seletor por bandeiras no canto superior direito entre Português, English e Español;
- interface, mensagens, tabelas e relatório Excel traduzidos no idioma selecionado;
- upload simultâneo de arquivos `.csv`, `.xlsx` e `.xls`;
- reconhecimento de aliases como `Qtd`, `Unidades`, `Preço` e `Valor Unitário`;
- conversão segura de datas ISO e brasileiras;
- validação de campos obrigatórios e regras de negócio;
- separação de registros rejeitados com justificativa;
- identificação de duplicidades preservando arquivo e linha de origem;
- comparação mensal de faturamento;
- sinalização de valores acima do percentil 95;
- log de processamento por arquivo;
- relatório Excel auditável com sete abas;
- interface Streamlit responsiva com modo de demonstração;
- testes automatizados do pipeline.

## Arquitetura

```text
Arquivos CSV/Excel
        │
        ▼
Leitura e reconhecimento de formato
        │
        ▼
Padronização de colunas, datas e moedas
        │
        ▼
Validação ──────► Registros rejeitados + motivo
        │
        ▼
Consolidação e detecção de anomalias
        │
        ├──────► Dashboard Streamlit
        └──────► Relatório Excel auditável
```

## Estrutura do projeto

```text
├── app.py                    # interface Streamlit
├── main.py                   # execução pelo terminal
├── src/
│   ├── leitura.py            # CSV e Excel
│   ├── limpeza.py            # normalização e conversões
│   ├── validacao.py          # regras de qualidade
│   ├── consolidacao.py       # indicadores e anomalias
│   ├── pipeline.py           # orquestração
│   └── relatorio.py          # exportação auditável
├── tests/                    # testes automatizados
├── dados_exemplo/            # três fontes inconsistentes
├── docs/images/              # capturas reais da aplicação
└── requirements.txt
```

## Executar localmente

```powershell
git clone https://github.com/felipecoutinho1/datatrust-consolidador-relatorios.git
cd consolidador-relatorios
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Acesse `http://localhost:8501` no navegador.

### Execução sem interface

```powershell
.\.venv\Scripts\python.exe main.py
```

Para processar outra pasta:

```powershell
.\.venv\Scripts\python.exe main.py --entrada "C:\relatorios" --saida "C:\resultado"
```

## Testes

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Os testes verificam o processamento das três fontes, a separação de erros,
duplicidades, totais consolidados e comparação entre períodos.

## Saída auditável

O arquivo `relatorio_consolidado.xlsx` contém:

1. Resumo;
2. Dados Consolidados;
3. Registros Rejeitados;
4. Comparação Mensal;
5. Produtos;
6. Anomalias;
7. Log Processamento.

## Tecnologias

Python · pandas · Streamlit · openpyxl · unittest

## Privacidade

Os arquivos são processados em memória durante a sessão da aplicação. O projeto
não implementa armazenamento permanente dos uploads. Para demonstrações públicas,
utilize somente dados fictícios ou anonimizados.

## Licença

Distribuído sob a licença MIT. Consulte [LICENSE](LICENSE).
