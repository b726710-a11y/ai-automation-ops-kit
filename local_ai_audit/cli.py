"""Command line: estimate VRAM for a local model and check whether a bind host stays private."""
import argparse
import json

from .network import is_private_bind
from .vram import estimate_vram_gb


def main(argv=None):
    parser = argparse.ArgumentParser(prog="local-ai-audit", description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("vram", help="estimate VRAM in GB")
    v.add_argument("--params-b", type=float, required=True, help="model size in billions of parameters")
    v.add_argument("--bits", type=int, default=4, help="quantization bits per weight (default 4)")
    v.add_argument("--context-k", type=int, default=8, help="context length in thousands of tokens (default 8)")
    n = sub.add_parser("bind", help="check a server bind host")
    n.add_argument("host")
    args = parser.parse_args(argv)
    if args.cmd == "vram":
        out = {"params_b": args.params_b, "bits": args.bits, "context_k": args.context_k,
               "estimated_vram_gb": estimate_vram_gb(args.params_b, bits=args.bits, context_k=args.context_k)}
    else:
        private = is_private_bind(args.host)
        out = {"host": args.host, "private_bind": private,
               "note": "loopback/private/CGNAT bind" if private else "reachable beyond this machine or its private network"}
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
