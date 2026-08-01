"""Padronização de colunas, textos, datas e valores monetários."""

from __future__ import annotations

import re
import unicodedata

import pandas as pd

from .config import ALIASES, COLUNAS_CANONICAS


def normalizar_nome_coluna(valor: object) -> str:
    texto = unicodedata.normalize("NFKD", str(valor)).encode("ascii", "ignore").decode()
    texto = re.sub(r"[^a-zA-Z0-9]+", "_", texto.strip().lower()).strip("_")
    return ALIASES.get(texto, texto)


def converter_moeda(serie: pd.Series) -> pd.Series:
    if pd.api.types.is_numeric_dtype(serie):
        return pd.to_numeric(serie, errors="coerce")
    texto = serie.astype("string").str.strip().str.replace(r"R\$|\s", "", regex=True)
    formato_br = texto.str.contains(r"\d+\.\d{3},\d{1,2}$", na=False) | texto.str.contains(",", na=False)
    texto.loc[formato_br] = texto.loc[formato_br].str.replace(".", "", regex=False).str.replace(",", ".", regex=False)
    texto.loc[~formato_br] = texto.loc[~formato_br].str.replace(",", "", regex=False)
    return pd.to_numeric(texto, errors="coerce")


def converter_datas(serie: pd.Series) -> pd.Series:
    """Converte datas ISO e brasileiras sem trocar dia e mês."""
    texto = serie.astype("string").str.strip()
    resultado = pd.Series(pd.NaT, index=serie.index, dtype="datetime64[us]")
    iso = texto.str.match(r"^\d{4}-\d{1,2}-\d{1,2}$", na=False)
    resultado.loc[iso] = pd.to_datetime(texto.loc[iso], format="%Y-%m-%d", errors="coerce")
    resultado.loc[~iso] = pd.to_datetime(
        texto.loc[~iso], errors="coerce", dayfirst=True, format="mixed"
    )
    return resultado


def padronizar(dados: pd.DataFrame, arquivo_origem: str) -> pd.DataFrame:
    dados = dados.copy()
    dados.columns = [normalizar_nome_coluna(coluna) for coluna in dados.columns]
    duplicadas = dados.columns[dados.columns.duplicated()].tolist()
    if duplicadas:
        raise ValueError(f"Colunas duplicadas após padronização: {', '.join(duplicadas)}")

    for coluna in COLUNAS_CANONICAS:
        if coluna not in dados.columns:
            dados[coluna] = pd.NA

    dados = dados[COLUNAS_CANONICAS].copy()
    dados.insert(0, "linha_origem", range(2, len(dados) + 2))
    dados.insert(0, "arquivo_origem", arquivo_origem)
    for coluna in ["produto", "vendedor", "regiao"]:
        dados[coluna] = dados[coluna].astype("string").str.strip()
        dados[coluna] = dados[coluna].replace("", pd.NA)
    dados["data"] = converter_datas(dados["data"])
    dados["quantidade"] = pd.to_numeric(dados["quantidade"], errors="coerce")
    dados["preco_unitario"] = converter_moeda(dados["preco_unitario"])
    return dados
