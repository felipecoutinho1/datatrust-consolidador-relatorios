"""Validação de registros e separação de dados rejeitados."""

from __future__ import annotations

import pandas as pd


def validar(dados: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    dados = dados.copy()
    motivos: list[list[str]] = [[] for _ in range(len(dados))]

    regras = [
        (dados["data"].isna(), "data inválida ou ausente"),
        (dados["produto"].isna(), "produto ausente"),
        (dados["vendedor"].isna(), "vendedor ausente"),
        (dados["regiao"].isna(), "região ausente"),
        (dados["quantidade"].isna(), "quantidade inválida ou ausente"),
        (dados["quantidade"].notna() & (dados["quantidade"] <= 0), "quantidade deve ser positiva"),
        (dados["preco_unitario"].isna(), "preço inválido ou ausente"),
        (dados["preco_unitario"].notna() & (dados["preco_unitario"] < 0), "preço não pode ser negativo"),
    ]
    for mascara, mensagem in regras:
        for posicao in mascara.to_numpy().nonzero()[0]:
            motivos[posicao].append(mensagem)

    chaves = ["data", "produto", "quantidade", "preco_unitario", "vendedor", "regiao"]
    duplicadas = dados.duplicated(subset=chaves, keep="first")
    for posicao in duplicadas.to_numpy().nonzero()[0]:
        motivos[posicao].append("registro duplicado")

    dados["motivo_erro"] = ["; ".join(lista) for lista in motivos]
    erros = dados[dados["motivo_erro"] != ""].copy()
    validos = dados[dados["motivo_erro"] == ""].drop(columns="motivo_erro").copy()
    validos["quantidade"] = validos["quantidade"].astype(int)
    validos["preco_unitario"] = validos["preco_unitario"].round(2)
    validos["valor_total"] = (validos["quantidade"] * validos["preco_unitario"]).round(2)
    return validos, erros
