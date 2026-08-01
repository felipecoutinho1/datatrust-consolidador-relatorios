"""Descoberta e leitura de relatórios CSV e Excel."""

from __future__ import annotations

from io import BytesIO
from pathlib import Path
from typing import BinaryIO, Iterable

import pandas as pd

EXTENSOES_SUPORTADAS = {".csv", ".xlsx", ".xls"}


def listar_arquivos(pasta: Path) -> list[Path]:
    return sorted(
        arquivo
        for arquivo in pasta.iterdir()
        if arquivo.is_file() and arquivo.suffix.lower() in EXTENSOES_SUPORTADAS
    )


def _ler_csv(origem) -> pd.DataFrame:
    tentativas = [
        {"sep": None, "engine": "python", "encoding": "utf-8-sig"},
        {"sep": None, "engine": "python", "encoding": "latin-1"},
    ]
    ultimo_erro: Exception | None = None
    for opcoes in tentativas:
        try:
            if hasattr(origem, "seek"):
                origem.seek(0)
            return pd.read_csv(origem, **opcoes)
        except (UnicodeDecodeError, pd.errors.ParserError) as erro:
            ultimo_erro = erro
    raise ValueError(f"Não foi possível interpretar o CSV: {ultimo_erro}")


def ler_arquivo(origem: Path | BinaryIO, nome: str | None = None) -> pd.DataFrame:
    nome_arquivo = nome or getattr(origem, "name", "arquivo.csv")
    extensao = Path(nome_arquivo).suffix.lower()
    if extensao == ".csv":
        return _ler_csv(origem)
    if extensao in {".xlsx", ".xls"}:
        if hasattr(origem, "seek"):
            origem.seek(0)
        return pd.read_excel(origem)
    raise ValueError(f"Formato não suportado: {extensao or 'sem extensão'}")


def arquivos_carregados(uploaded_files: Iterable) -> list[tuple[str, BytesIO]]:
    return [(arquivo.name, BytesIO(arquivo.getvalue())) for arquivo in uploaded_files]
