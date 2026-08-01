"""Orquestração do fluxo completo de processamento."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import pandas as pd

from .consolidacao import consolidar, criar_indicadores, detectar_anomalias
from .leitura import ler_arquivo
from .limpeza import padronizar
from .validacao import validar


@dataclass
class ResultadoPipeline:
    consolidado: pd.DataFrame
    erros: pd.DataFrame
    por_periodo: pd.DataFrame
    por_produto: pd.DataFrame
    anomalias: pd.DataFrame
    indicadores: dict[str, object]
    log: pd.DataFrame


def processar_arquivos(arquivos: Iterable[Path | tuple[str, object]]) -> ResultadoPipeline:
    tabelas_validas: list[pd.DataFrame] = []
    tabelas_erros: list[pd.DataFrame] = []
    logs: list[dict[str, object]] = []

    itens = list(arquivos)
    for item in itens:
        nome, origem = (item if isinstance(item, tuple) else (item.name, item))
        try:
            bruto = ler_arquivo(origem, nome)
            padronizado = padronizar(bruto, nome)
            validos, erros = validar(padronizado)
            tabelas_validas.append(validos)
            tabelas_erros.append(erros)
            logs.append({"arquivo": nome, "status": "processado", "linhas": len(bruto), "validas": len(validos), "rejeitadas": len(erros), "mensagem": ""})
        except Exception as erro:
            logs.append({"arquivo": nome, "status": "falha", "linhas": 0, "validas": 0, "rejeitadas": 0, "mensagem": str(erro)})

    if not tabelas_validas:
        raise ValueError("Nenhum arquivo pôde ser processado com sucesso.")
    validos = pd.concat(tabelas_validas, ignore_index=True)
    erros = pd.concat(tabelas_erros, ignore_index=True) if tabelas_erros else pd.DataFrame()
    consolidados, por_periodo, por_produto = consolidar(validos)
    anomalias = detectar_anomalias(consolidados)
    indicadores = criar_indicadores(consolidados, erros, len(itens))
    return ResultadoPipeline(consolidados, erros, por_periodo, por_produto, anomalias, indicadores, pd.DataFrame(logs))
