from __future__ import annotations

import pathlib
import subprocess
import sys
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


class LabSmokeTests(unittest.TestCase):
    def run_lab(self, relative: str) -> str:
        proc = subprocess.run(
            [sys.executable, str(ROOT / relative), "--quick"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=True,
        )
        return proc.stdout

    def test_latent_dynamics(self) -> None:
        output = self.run_lab("labs/01_latent_dynamics/run.py")
        self.assertIn("Test transition accuracy", output)

    def test_imagination_planning(self) -> None:
        output = self.run_lab("labs/02_imagination_planning/run.py")
        self.assertIn("Success:", output)

    def test_jepa_latent_prediction(self) -> None:
        output = self.run_lab("labs/03_jepa_latent_prediction/run.py")
        self.assertIn("Latent future accuracy", output)


if __name__ == "__main__":
    unittest.main()

