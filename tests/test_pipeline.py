from pathlib import Path
import unittest

from src.leitura import listar_arquivos
from src.pipeline import processar_arquivos


PASTA_PROJETO = Path(__file__).resolve().parents[1]


class TestPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.resultado = processar_arquivos(listar_arquivos(PASTA_PROJETO / "dados_exemplo"))

    def test_processa_todos_os_arquivos(self):
        self.assertEqual(self.resultado.indicadores["arquivos_processados"], 3)
        self.assertTrue((self.resultado.log["status"] == "processado").all())

    def test_separa_registros_invalidos_e_duplicados(self):
        self.assertEqual(len(self.resultado.consolidado), 13)
        self.assertEqual(len(self.resultado.erros), 5)
        motivos = " ".join(self.resultado.erros["motivo_erro"].tolist())
        self.assertIn("registro duplicado", motivos)
        self.assertIn("data inválida", motivos)

    def test_calcula_valores_e_periodos(self):
        self.assertAlmostEqual(self.resultado.consolidado["valor_total"].sum(), 25466.50, places=2)
        self.assertEqual(self.resultado.por_periodo["periodo"].tolist(), ["2026-01", "2026-02", "2026-03"])


if __name__ == "__main__":
    unittest.main()
