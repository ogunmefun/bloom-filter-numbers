"""Exercise the public launcher from a different working directory."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class LauncherTests(unittest.TestCase):
    def test_demo_from_another_directory_with_spaces(self):
        original = (ROOT / "results" / "demo.txt").read_bytes()
        with tempfile.TemporaryDirectory(prefix="bloom launcher ") as folder:
            target = Path(folder) / "new results"
            result = subprocess.run(
                [sys.executable, str(ROOT / "run.py"), "demo", "--output-dir", str(target)],
                cwd=folder, capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue((target / "demo.txt").is_file())
            self.assertIn("2654", (target / "demo.txt").read_text())
            self.assertEqual(original, (ROOT / "results" / "demo.txt").read_bytes())


if __name__ == "__main__":
    unittest.main()

