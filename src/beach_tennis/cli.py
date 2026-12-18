"""CLI: demo | plan <file.json> | grafico [out.svg] | serve | --version."""
import json
import sys

from .core import DEMO, analyze
from .grafico import grafico_svg
from .server import serve


def _print(result):
    print(json.dumps(result, indent=2, ensure_ascii=False))


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] in ("--version", "version"):
        print("ara1726 1.0.0")
        return 0
    if args and args[0] == "demo":
        _print(analyze(DEMO))
        return 0
    if len(args) >= 2 and args[0] == "plan":
        try:
            with open(args[1], encoding="utf-8") as fh:
                _print(analyze(json.load(fh)))
            return 0
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
    if args and args[0] == "grafico":
        svg = grafico_svg()
        if len(args) >= 2:
            with open(args[1], "w", encoding="utf-8", newline="\n") as fh:
                fh.write(svg)
            print(f"wrote {args[1]}")
        else:
            sys.stdout.write(svg)
        return 0
    if args and args[0] == "serve":
        serve()
        return 0
    print("usage: ara1726 <demo|plan <file.json>|grafico [out.svg]|serve|--version>", file=sys.stderr)
    return 1
