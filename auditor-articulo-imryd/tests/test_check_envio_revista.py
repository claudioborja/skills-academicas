import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "auditor-articulo-imryd/scripts/check_envio_revista.py"


class PerfilRevistaTest(unittest.TestCase):
    def test_perfil_mixto_genera_informes_markdown_y_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            manuscript = directory / "articulo.md"
            profile = directory / "revista.json"
            markdown = directory / "envio.md"
            report = directory / "envio.json"
            manuscript.write_text(
                "# Artículo\n\n## Resumen\n\nTexto del resumen.\n\n## Discusión\n\nTexto.\n",
                encoding="utf-8",
            )
            profile.write_text(
                json.dumps({
                    "secciones": ["resumen", "metodos"],
                    "resumen_max_palabras": 250,
                    "revision_manual": ["Verificar suplementos"],
                }),
                encoding="utf-8",
            )

            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(manuscript), "--perfil", str(profile),
                 "--out", str(markdown), "--json-out", str(report)],
                cwd=ROOT,
                capture_output=True,
                encoding="utf-8",
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, "")
            rows = json.loads(report.read_text(encoding="utf-8"))
            self.assertEqual(rows, [
                {"check": "resumen", "ok": True, "severity": "baja", "estado": "ok"},
                {"check": "metodos", "ok": False, "severity": "alta", "estado": "revisar"},
                {"check": "resumen_max_palabras", "ok": None, "estado": "pendiente",
                 "severity": "media", "limite": 250},
                {"check": "Verificar suplementos", "ok": None, "estado": "pendiente",
                 "severity": "media"},
            ])
            table = [line for line in markdown.read_text(encoding="utf-8").splitlines()
                     if line.startswith("|")]
            self.assertEqual(table[2:], [
                "| resumen | ok | baja |",
                "| metodos | revisar | alta |",
                "| resumen_max_palabras | pendiente (máximo de 250 palabras) | media |",
                "| Verificar suplementos | pendiente | media |",
            ])


if __name__ == "__main__":
    unittest.main()
