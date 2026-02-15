import argparse
import sys

from .calculator import calculate


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Simple calculator CLI")
    parser.add_argument("op", choices=["add", "sub", "mul", "div"])
    parser.add_argument("a", type=float)
    parser.add_argument("b", type=float)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        result = calculate(args.op, args.a, args.b)
        print(result)
        return 0
    except ZeroDivisionError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
