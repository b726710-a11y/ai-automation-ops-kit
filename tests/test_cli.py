import subprocess
import sys
import unittest


class TestCommandLines(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-B", "-m", *args], capture_output=True, text=True, timeout=30)

    def test_vram_cli(self):
        r = self.run_cli("local_ai_audit.cli", "vram", "--params-b", "8", "--bits", "4", "--context-k", "16")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("estimated_vram_gb", r.stdout)

    def test_bind_cli_flags_wildcard(self):
        r = self.run_cli("local_ai_audit.cli", "bind", "0.0.0.0")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('"private_bind": false', r.stdout)

    def test_key_cli_is_deterministic(self):
        a = self.run_cli("workflow_kit.cli", "key", "acme", "charge", "ord-1")
        b = self.run_cli("workflow_kit.cli", "key", "acme", "charge", "ord-1")
        self.assertEqual(a.returncode, 0, a.stderr)
        self.assertEqual(a.stdout, b.stdout)
