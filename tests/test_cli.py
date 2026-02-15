import subprocess
import sys
import unittest


class TestCli(unittest.TestCase):
    def run_cli(self, *args: str):
        return subprocess.run(
            [sys.executable, "-m", "calc", *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_cli_success(self):
        proc = self.run_cli("add", "2", "3")
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout.strip(), "5.0")

    def test_cli_zero_division(self):
        proc = self.run_cli("div", "2", "0")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("cannot divide by zero", proc.stderr)


if __name__ == "__main__":
    unittest.main()
