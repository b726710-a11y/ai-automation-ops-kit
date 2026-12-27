import unittest
from workflow_kit.idempotency import IdempotencyLedger
from workflow_kit.resilience import CircuitBreaker
from workflow_kit.accounting import LedgerSummary, sum_valid_receipts
from workflow_kit.qa_gate import scan_for_secrets

class TestWorkflowKit(unittest.TestCase):
    def test_timeout_blocks_duplicate_call(self):
        l = IdempotencyLedger()
        k = l.make_key('acme', 'charge', 'ord-1', revision=1)
        self.assertTrue(l.reserve(k, {'usd': 39.0}))
        l.mark_uncertain(k, 'timeout')
        self.assertFalse(l.reserve(k, {'usd': 39.0}))
        self.assertEqual(l.state(k), 'uncertain')

    def test_revision_key_distinct(self):
        self.assertNotEqual(IdempotencyLedger.make_key('a', 'b', 'c', 1), IdempotencyLedger.make_key('a', 'b', 'c', 2))

    def test_circuit_breaker_lifecycle(self):
        cb = CircuitBreaker(failure_threshold=2, cooldown_seconds=20.0)
        cb.record_failure(10.0); cb.record_failure(11.0)
        self.assertFalse(cb.allow_request(15.0))
        self.assertTrue(cb.allow_request(35.0))
        cb.record_success()
        self.assertTrue(cb.allow_request(36.0))

    def test_accounting_excludes_simulated_and_handles_unknown(self):
        s = LedgerSummary(confirmed_receipts_usd=390.0, fees_usd=14.0, infra_cost_usd=None)
        self.assertIsNone(s.operating_profit_usd())
        s2 = LedgerSummary(confirmed_receipts_usd=390.0, fees_usd=14.0, infra_cost_usd=6.0)
        self.assertEqual(s2.operating_profit_usd(), 370.0)
        total = sum_valid_receipts([{'amount_usd': 39.0, 'confirmed': True, 'independent_buyer': True}, {'amount_usd': 39.0, 'confirmed': True, 'independent_buyer': True, 'simulated': True}])
        self.assertEqual(total, 39.0)

    def test_qa_secret_scanner(self):
        self.assertEqual(scan_for_secrets('clean text'), [])
        self.assertEqual(scan_for_secrets('ghp' + '_' + 'a' * 24), ['github_token'])
