"""Command line: derive a deterministic idempotency key and scan text files for leaked secrets."""
import argparse
import json
from pathlib import Path

from .idempotency import IdempotencyLedger
from .qa_gate import scan_for_secrets


def main(argv=None):
    parser = argparse.ArgumentParser(prog="workflow-kit", description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("key", help="deterministic idempotency key")
    k.add_argument("tenant")
    k.add_argument("action")
    k.add_argument("resource_id")
    k.add_argument("--revision", type=int, default=1)
    s = sub.add_parser("scan", help="scan files for secret patterns")
    s.add_argument("paths", nargs="+")
    args = parser.parse_args(argv)
    if args.cmd == "key":
        print(IdempotencyLedger.make_key(args.tenant, args.action, args.resource_id, revision=args.revision))
        return 0
    findings = {}
    for p in args.paths:
        hits = scan_for_secrets(Path(p).read_text(encoding="utf-8", errors="replace"))
        if hits:
            findings[p] = hits
    print(json.dumps({"scanned": len(args.paths), "findings": findings}, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
