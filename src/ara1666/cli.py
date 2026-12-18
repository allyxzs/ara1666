"""CLI of ARA 1666 Botany Field Guide Builder."""
import argparse
import json
import sys

from .core import VERSION, analyze, demo_result, grafico_svg
from .server import serve


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1666 " + VERSION)
        return 0
    ap = argparse.ArgumentParser(prog="ara1666")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "analyze", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        print("ARA 1666 — Botany Field Guide Builder (demo, 2026-12-18)")
        print(json.dumps(demo_result(), indent=2))
    elif a.cmd == "analyze":
        if not a.arg:
            print("usage: ara1666 analyze exemplo/input.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            print(json.dumps(analyze(json.load(f)), indent=2))
    elif a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(grafico_svg())
        print("wrote", out)
    elif a.cmd == "serve":
        serve()
    return 0
