"""Execução do consolidador pelo terminal."""

from __future__ import annotations

import argparse
from pathlib import Path

from src.config import PASTA_DADOS_EXEMPLO, PASTA_RESULTADOS
from src.leitura import listar_arquivos
from src.pipeline import processar_arquivos
from src.relatorio import exportar_csvs, exportar_excel


def main() -> int:
    parser = argparse.ArgumentParser(description="Consolida e valida relatórios CSV/Excel.")
    parser.add_argument("--entrada", type=Path, default=PASTA_DADOS_EXEMPLO, help="Pasta com relatórios de entrada")
    parser.add_argument("--saida", type=Path, default=PASTA_RESULTADOS, help="Pasta dos resultados")
    argumentos = parser.parse_args()

    arquivos = listar_arquivos(argumentos.entrada)
    if not arquivos:
        parser.error(f"Nenhum CSV ou Excel encontrado em {argumentos.entrada}")
    resultado = processar_arquivos(arquivos)
    exportar_excel(resultado, argumentos.saida / "relatorio_consolidado.xlsx")
    exportar_csvs(resultado, argumentos.saida)

    print("Processamento concluído")
    for chave, valor in resultado.indicadores.items():
        print(f"- {chave}: {valor}")
    print(f"- saída: {argumentos.saida.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
