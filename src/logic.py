import argparse
from itertools import product


def _bit(value: int) -> int:
    if type(value) is not int or value not in (0, 1): raise ValueError("input must be integer 0 or 1")
    return value


def gate(name: str, a: int, b: int | None = None) -> int:
    a = _bit(a)
    if name == "NOT":
        if b is not None: raise ValueError("NOT takes one input")
        return 1 - a
    if b is None: raise ValueError("two-input gate requires b")
    b = _bit(b)
    operations = {"AND": lambda: a & b, "OR": lambda: a | b, "XOR": lambda: a ^ b}
    if name in operations: return operations[name]()
    if name == "NAND": return 1 - (a & b)
    if name == "NOR": return 1 - (a | b)
    if name == "XNOR": return 1 - (a ^ b)
    raise ValueError(f"unsupported gate: {name}")


def truth_table(name: str) -> list[tuple[int, ...]]:
    if name == "NOT": return [(a, gate(name, a)) for a in (0, 1)]
    return [(a, b, gate(name, a, b)) for a, b in product((0, 1), repeat=2)]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("gate", choices=("AND", "OR", "NOT", "NAND", "NOR", "XOR", "XNOR"), default="XOR", nargs="?")
    name = parser.parse_args().gate
    print("truth table:", truth_table(name))

if __name__ == "__main__": main()
