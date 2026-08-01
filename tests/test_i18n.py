from pathlib import Path
import tempfile
import unittest

from openpyxl import load_workbook

from src.i18n import SHEET_NAMES, TEXTS, translate_dataframe
from src.leitura import listar_arquivos
from src.pipeline import processar_arquivos
from src.relatorio import exportar_excel


PROJECT = Path(__file__).resolve().parents[1]


class TestInternationalization(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = processar_arquivos(listar_arquivos(PROJECT / "dados_exemplo"))

    def test_all_languages_have_the_same_interface_keys(self):
        self.assertEqual(set(TEXTS["pt"]), set(TEXTS["en"]))
        self.assertEqual(set(TEXTS["pt"]), set(TEXTS["es"]))

    def test_translates_columns_and_error_reasons(self):
        english = translate_dataframe(self.result.erros, "en")
        spanish = translate_dataframe(self.result.erros, "es")
        self.assertIn("Error reason", english.columns)
        self.assertIn("Motivo del error", spanish.columns)
        self.assertIn("duplicate record", " ".join(english["Error reason"].tolist()))
        self.assertIn("registro duplicado", " ".join(spanish["Motivo del error"].tolist()))

    def test_exports_localized_workbooks(self):
        with tempfile.TemporaryDirectory() as folder:
            for language in ("pt", "en", "es"):
                path = Path(folder) / f"report_{language}.xlsx"
                exportar_excel(self.result, path, language=language)
                workbook = load_workbook(path, read_only=True)
                try:
                    self.assertEqual(workbook.sheetnames, SHEET_NAMES[language])
                finally:
                    workbook.close()


if __name__ == "__main__":
    unittest.main()
