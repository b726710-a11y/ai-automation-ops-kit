import unittest
from local_ai_audit.vram import estimate_vram_gb
from local_ai_audit.network import is_private_bind

class TestLocalAiAudit(unittest.TestCase):
    def test_vram(self):
        self.assertLess(estimate_vram_gb(8.0, bits=4, context_k=16), 8.0)
        self.assertGreater(estimate_vram_gb(70.0, bits=4, context_k=8), 35.0)
    def test_network(self):
        self.assertTrue(is_private_bind('127.0.0.1'))
        self.assertTrue(is_private_bind('100.110.209.94'))
        self.assertFalse(is_private_bind('0.0.0.0'))
