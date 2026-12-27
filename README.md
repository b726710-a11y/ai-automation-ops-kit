# AI Automation Ops Kit

Small, zero-dependency Python 3.10+ utilities for running AI automation and local LLMs safely.
Every module ships with the unit tests that verify it.

## What is inside

| Area | Module | Use it for |
|---|---|---|
| Local AI readiness | local_ai_audit/vram.py | Estimate VRAM from parameter count, quantization bits and context length |
| Local AI readiness | local_ai_audit/network.py | Check whether a server bind host is loopback, private or CGNAT, or exposed (e.g. 0.0.0.0) |
| Reliable workflows | workflow_kit/idempotency.py | SQLite write-ahead idempotency ledger with an explicit uncertain state after timeouts |
| Reliable workflows | workflow_kit/resilience.py | Deterministic circuit breaker with cooldown |
| Reliable workflows | workflow_kit/accounting.py | P&L summary that reports unknown instead of guessing, and ignores simulated receipts |
| Reliable workflows | workflow_kit/qa_gate.py | Secret-pattern scanner for deliverables |
| Agent runtimes | agent_kit/contracts.py | Allowlisted tool registry with required-argument checks |
| Agent runtimes | agent_kit/two_phase.py | Reserve/confirm ledger that blocks duplicate dispatches |

## Quick start

```bash
python3 -B -m unittest discover -s tests -v

python3 -m local_ai_audit.cli vram --params-b 8 --bits 4 --context-k 16
python3 -m local_ai_audit.cli bind 127.0.0.1

python3 -m workflow_kit.cli key acme send_invoice inv-2026-01 --revision 1
python3 -m workflow_kit.cli scan README.md
```

## Further reading

- Free checklist and audit lab (pay what you want, $0+): [Private & Local AI Readiness Kit](https://7657937049883.gumroad.com/l/private-local-ai-readiness-kit-v1)
- Longer playbooks with the same tested labs: [Production AI Business Automation](https://7657937049883.gumroad.com/l/production-ai-business-automation-v1/NEWYEAR2027) and [Build Your Own Autonomous AI System](https://7657937049883.gumroad.com/l/build-autonomous-ai-system-v1/NEWYEAR2027)

## License

MIT. See [LICENSE](LICENSE).
