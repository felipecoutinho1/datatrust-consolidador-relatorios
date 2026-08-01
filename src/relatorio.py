"""Exportação do pacote auditável em Excel e CSV."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .pipeline import ResultadoPipeline
from .i18n import COLUMN_TRANSLATIONS, SHEET_NAMES, translate_dataframe


def exportar_excel(resultado: ResultadoPipeline, destino: Path, language: str = "pt") -> Path:
    destino.parent.mkdir(parents=True, exist_ok=True)
    indicadores = pd.DataFrame(
        [(chave, valor) for chave, valor in resultado.indicadores.items()],
        columns=["indicador", "valor"],
    )
    sheets = SHEET_NAMES[language]
    frames = [
        indicadores, resultado.consolidado, resultado.erros, resultado.por_periodo,
        resultado.por_produto, resultado.anomalias, resultado.log,
    ]
    with pd.ExcelWriter(destino, engine="openpyxl") as writer:
        for sheet_name, dataframe in zip(sheets, frames):
            translate_dataframe(dataframe, language).to_excel(
                writer, sheet_name=sheet_name, index=False
            )
    _formatar(destino, language)
    return destino


def exportar_csvs(resultado: ResultadoPipeline, pasta: Path) -> None:
    pasta.mkdir(parents=True, exist_ok=True)
    resultado.consolidado.to_csv(pasta / "dados_consolidados.csv", index=False, encoding="utf-8-sig")
    resultado.erros.to_csv(pasta / "registros_rejeitados.csv", index=False, encoding="utf-8-sig")


def _formatar(caminho: Path, language: str) -> None:
    workbook = load_workbook(caminho)
    for planilha in workbook.worksheets:
        planilha.freeze_panes = "A2"
        planilha.auto_filter.ref = planilha.dimensions
        planilha.sheet_view.showGridLines = False
        for celula in planilha[1]:
            celula.fill = PatternFill("solid", fgColor="17365D")
            celula.font = Font(color="FFFFFF", bold=True)
            celula.alignment = Alignment(horizontal="center")
        for coluna in planilha.columns:
            letra = get_column_letter(coluna[0].column)
            largura = max(len(str(celula.value or "")) for celula in coluna) + 2
            planilha.column_dimensions[letra].width = min(max(largura, 12), 35)
        cabecalhos = {celula.value: celula.column for celula in planilha[1]}
        date_header = COLUMN_TRANSLATIONS[language]["data"]
        for nome in {date_header} & cabecalhos.keys():
            for celula in planilha.iter_cols(min_col=cabecalhos[nome], max_col=cabecalhos[nome], min_row=2):
                for item in celula:
                    item.number_format = "dd/mm/yyyy"
        money_headers = {
            COLUMN_TRANSLATIONS[language]["preco_unitario"],
            COLUMN_TRANSLATIONS[language]["valor_total"],
            COLUMN_TRANSLATIONS[language]["faturamento"],
        }
        for nome in money_headers & cabecalhos.keys():
            for celula in planilha.iter_cols(min_col=cabecalhos[nome], max_col=cabecalhos[nome], min_row=2):
                for item in celula:
                    item.number_format = 'R$ #,##0.00'
        variation_header = COLUMN_TRANSLATIONS[language]["variacao_faturamento_pct"]
        if variation_header in cabecalhos:
            for linha in range(2, planilha.max_row + 1):
                planilha.cell(linha, cabecalhos[variation_header]).number_format = "0.0%"
    resumo = workbook[SHEET_NAMES[language][0]]
    resumo.column_dimensions["A"].width = 30
    resumo.column_dimensions["B"].width = 22
    for linha in range(2, resumo.max_row + 1):
        indicador = resumo.cell(linha, 1).value
        if indicador in {"taxa de qualidade", "quality rate", "tasa de calidad"}:
            resumo.cell(linha, 2).number_format = "0.0%"
        elif indicador in {"faturamento total", "total revenue", "facturación total"}:
            resumo.cell(linha, 2).number_format = 'R$ #,##0.00'
    workbook.save(caminho)
