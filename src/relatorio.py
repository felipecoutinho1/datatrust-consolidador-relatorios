"""Exportação do pacote auditável em Excel e CSV."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .pipeline import ResultadoPipeline


def exportar_excel(resultado: ResultadoPipeline, destino: Path) -> Path:
    destino.parent.mkdir(parents=True, exist_ok=True)
    indicadores = pd.DataFrame(
        [(chave, valor) for chave, valor in resultado.indicadores.items()],
        columns=["indicador", "valor"],
    )
    with pd.ExcelWriter(destino, engine="openpyxl") as writer:
        indicadores.to_excel(writer, sheet_name="Resumo", index=False)
        resultado.consolidado.to_excel(writer, sheet_name="Dados Consolidados", index=False)
        resultado.erros.to_excel(writer, sheet_name="Registros Rejeitados", index=False)
        resultado.por_periodo.to_excel(writer, sheet_name="Comparação Mensal", index=False)
        resultado.por_produto.to_excel(writer, sheet_name="Produtos", index=False)
        resultado.anomalias.to_excel(writer, sheet_name="Anomalias", index=False)
        resultado.log.to_excel(writer, sheet_name="Log Processamento", index=False)
    _formatar(destino)
    return destino


def exportar_csvs(resultado: ResultadoPipeline, pasta: Path) -> None:
    pasta.mkdir(parents=True, exist_ok=True)
    resultado.consolidado.to_csv(pasta / "dados_consolidados.csv", index=False, encoding="utf-8-sig")
    resultado.erros.to_csv(pasta / "registros_rejeitados.csv", index=False, encoding="utf-8-sig")


def _formatar(caminho: Path) -> None:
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
        for nome in {"data"} & cabecalhos.keys():
            for celula in planilha.iter_cols(min_col=cabecalhos[nome], max_col=cabecalhos[nome], min_row=2):
                for item in celula:
                    item.number_format = "dd/mm/yyyy"
        for nome in {"preco_unitario", "valor_total", "faturamento"} & cabecalhos.keys():
            for celula in planilha.iter_cols(min_col=cabecalhos[nome], max_col=cabecalhos[nome], min_row=2):
                for item in celula:
                    item.number_format = 'R$ #,##0.00'
        if "variacao_faturamento_pct" in cabecalhos:
            for linha in range(2, planilha.max_row + 1):
                planilha.cell(linha, cabecalhos["variacao_faturamento_pct"]).number_format = "0.0%"
    resumo = workbook["Resumo"]
    resumo.column_dimensions["A"].width = 30
    resumo.column_dimensions["B"].width = 22
    for linha in range(2, resumo.max_row + 1):
        indicador = resumo.cell(linha, 1).value
        if indicador == "taxa_qualidade":
            resumo.cell(linha, 2).number_format = "0.0%"
        elif indicador == "faturamento_total":
            resumo.cell(linha, 2).number_format = 'R$ #,##0.00'
    workbook.save(caminho)
