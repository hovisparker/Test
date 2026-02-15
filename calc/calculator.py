from typing import Callable


def add(a: float, b: float) -> float:
    return a + b


def sub(a: float, b: float) -> float:
    return a - b


def mul(a: float, b: float) -> float:
    return a * b


def div(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b


OPS: dict[str, Callable[[float, float], float]] = {
    "add": add,
    "sub": sub,
    "mul": mul,
    "div": div,
}


def calculate(op: str, a: float, b: float) -> float:
    if op not in OPS:
        raise ValueError(f"unsupported operation: {op}")
    return OPS[op](a, b)
