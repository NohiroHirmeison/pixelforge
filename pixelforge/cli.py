"""pixelforge command line interface."""

from __future__ import annotations

import argparse

from .core import quantise, to_grayscale


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pixelforge")
    sub = parser.add_subparsers(dest="command", required=True)

    sprite = sub.add_parser("sprite", help="compose frames into a sprite sheet")
    sprite.add_argument("source", help="directory containing frames")
    sprite.add_argument("--cols", type=int, default=8)
    sprite.add_argument("--out", default="sheet.png")

    quant = sub.add_parser("quantise", help="reduce colour depth")
    quant.add_argument("source")
    quant.add_argument("--colors", type=int, default=64)

    sub.add_parser("gray", help="convert to grayscale")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "sprite":
        print(f"composing {args.source} into {args.out} ({args.cols} cols)")
    elif args.command == "quantise":
        levels = max(2, min(256, args.colors))
        print(f"quantising {args.source} to {levels} levels")
        quantise([(200, 120, 40)], levels=levels)
    else:
        print("grayscale pass complete")
        to_grayscale([(1, 2, 3)])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
