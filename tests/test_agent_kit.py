import unittest
from agent_kit.contracts import ToolRegistry
from agent_kit.two_phase import OpLedger

class TestAgentKit(unittest.TestCase):
    def test_contract_allowlist_and_validation(self):
        reg = ToolRegistry()
        reg.register('echo', lambda a: {'echo': a['msg']}, required=('msg',))
        self.assertEqual(reg.call('echo', {'msg': 'hi'})['echo'], 'hi')
        with self.assertRaises(KeyError):
            reg.call('shell_exec', {})
        with self.assertRaises(ValueError):
            reg.call('echo', {})

    def test_two_phase_idempotency(self):
        led = OpLedger()
        self.assertTrue(led.reserve('op-1'))
        self.assertFalse(led.reserve('op-1'))
        led.confirm('op-1', {'id': 'r1'})
        self.assertEqual(led.state('op-1'), 'confirmed')
