import json
import tempfile
import unittest
from pathlib import Path

from json_pretty import main


class JsonPrettyTests(unittest.TestCase):
    def test_reformat_in_place(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.json"
            path.write_text('{"name":"LUST DEV","active":true}', encoding="utf-8")
            import sys
            original = sys.argv
            try:
                sys.argv = ["json_pretty.py", str(path), "--in-place"]
                main()
            finally:
                sys.argv = original
            self.assertEqual(json.loads(path.read_text(encoding="utf-8"))["active"], True)
            self.assertIn("\n  \"name\"", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
