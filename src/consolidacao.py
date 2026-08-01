"""Consolidação, indicadores e detecção simples de anomalias."""

from __future__ import annotations

import pandas as pd


def consolidar(dados: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    consolidado = dados.sort_values(["data", "arquivo_origem", "linha_origem"]).reset_index(drop=True)
    por_periodo = (
        consolidado.assign(periodo=consolidado["data"].dt.to_period("M").astype(str))
        .groupby("periodo", as_index=False)
        .agg(faturamento=("valor_total", "sum"), unidades=("quantidade", "sum"), registros=("produto", "size"))
        .sort_values("periodo")
    )
    por_periodo["variacao_faturamento_pct"] = por_periodo["faturamento"].pct_change()

    por_produto = (
        consolidado.groupby("produto", as_index=False)
        .agg(faturamento=("valor_total", "sum"), unidades=("quantidade", "sum"), vendas=("produto", "size"))
        .sort_values("faturamento", ascending=False)
    )
    return consolidado, por_periodo, por_produto


def detectar_anomalias(consolidado: pd.DataFrame) -> pd.DataFrame:
    if consolidado.empty:
        return consolidado.assign(motivo_anomalia=pd.Series(dtype="string"))
    limite = consolidado["valor_total"].quantile(0.95)
    anomalias = consolidado[consolidado["valor_total"] > limite].copy()
    anomalias["motivo_anomalia"] = f"valor acima do percentil 95 (R$ {limite:,.2f})"
    return anomalias


def criar_indicadores(consolidado: pd.DataFrame, erros: pd.DataFrame, arquivos: int) -> dict[str, object]:
    return {
        "arquivos_processados": arquivos,
        "registros_validos": len(consolidado),
        "registros_rejeitados": len(erros),
        "taxa_qualidade": len(consolidado) / max(len(consolidado) + len(erros), 1),
        "faturamento_total": float(consolidado["valor_total"].sum()),
        "unidades_vendidas": int(consolidado["quantidade"].sum()),
    }
