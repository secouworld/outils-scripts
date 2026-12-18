import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "empreinte_sha256.py"


class EmpreinteTests(unittest.TestCase):
    def test_calcul_et_comparaisons(self):
        with tempfile.TemporaryDirectory() as dossier:
            fichier = Path(dossier) / "exemple.bin"
            contenu = b"exemple\x00" * 200000
            fichier.write_bytes(contenu)
            attendu = hashlib.sha256(contenu).hexdigest()
            for valeur, code in [(attendu.upper(), 0), ("0" * 64, 1)]:
                with self.subTest(valeur=valeur[:8]):
                    result = subprocess.run(
                        [sys.executable, str(SCRIPT), str(fichier), "--attendu", valeur],
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(result.returncode, code)
                    self.assertIn(attendu, result.stdout)
            self.assertEqual(fichier.read_bytes(), contenu)

    def test_fichier_absent_et_empreinte_invalide(self):
        with tempfile.TemporaryDirectory() as dossier:
            fichier = Path(dossier) / "absent"
            for args in [[str(fichier)], [str(fichier), "--attendu", "abc"]]:
                with self.subTest(args=args):
                    result = subprocess.run(
                        [sys.executable, str(SCRIPT), *args],
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(result.returncode, 2)
                    self.assertTrue(result.stderr)


if __name__ == "__main__":
    unittest.main()
