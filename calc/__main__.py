import argparse
from .calculator import add, sub, mul, div


def main() -> int:
    parser = argparse.ArgumentParser(description="Simple calculator CLI")
    parser.add_argument("op", choices=["add", "sub", "mul", "div"])
    parser.add_argument("a", type=float)
    parser.add_argument("b", type=float)
    args = parser.parse_args()

    ops = {
        "add": add,
        "sub": sub,
        "mul": mul,
        "div": div,
    }

    result = ops[args.op](args.a, args.b)
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
