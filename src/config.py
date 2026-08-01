"""Configurações e regras compartilhadas pelo projeto."""

from pathlib import Path

PASTA_PROJETO = Path(__file__).resolve().parents[1]
PASTA_DADOS_EXEMPLO = PASTA_PROJETO / "dados_exemplo"
PASTA_RESULTADOS = PASTA_PROJETO / "resultados"

COLUNAS_CANONICAS = [
    "data",
    "produto",
    "quantidade",
    "preco_unitario",
    "vendedor",
    "regiao",
]

ALIASES = {
    "data": "data",
    "data_venda": "data",
    "data_da_venda": "data",
    "dt_venda": "data",
    "produto": "produto",
    "item": "produto",
    "descricao_produto": "produto",
    "quantidade": "quantidade",
    "qtd": "quantidade",
    "unidades": "quantidade",
    "preco_unitario": "preco_unitario",
    "preco": "preco_unitario",
    "valor_unitario": "preco_unitario",
    "vendedor": "vendedor",
    "consultor": "vendedor",
    "responsavel": "vendedor",
    "regiao": "regiao",
    "regional": "regiao",
    "filial": "regiao",
}
