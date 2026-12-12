from __future__ import annotations
import re
from typing import Callable
from sympy import Symbol, Eq, solve, symbols


def symbol_factory():
    symbol_cache: dict[str, Symbol] = {}

    def get_symbol(name: str, coord: str) -> Symbol:
        key = f"{name}_{coord}"

        if key in symbol_cache:
            return symbol_cache[key]

        symbol = symbols(key)
        symbol_cache[key] = symbol
        return symbol

    return get_symbol


def parse(data: list[str], get_symbol: Callable[[str, str], Symbol]) -> list[Eq]:
    equations: list[Eq] = []

    for line in data:
        if match := re.match(r"^([A-Z]+) is at (\d+),(\d+)", line):
            name, x, y = match.groups()
            s_x = get_symbol(name, "x")
            s_y = get_symbol(name, "y")
            equations.extend([Eq((s_x), int(x)), Eq((s_y), int(y))])
        elif match := re.match(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            name, a, b = match.groups()
            s_x = get_symbol(name, "x")
            s_y = get_symbol(name, "y")
            a_s_x = get_symbol(a, "x")
            a_s_y = get_symbol(a, "y")
            b_s_x = get_symbol(b, "x")
            b_s_y = get_symbol(b, "y")
            equations.extend(
                [Eq(s_x, (a_s_x + b_s_x) / 2), Eq(s_y, (a_s_y + b_s_y) / 2)]
            )
        elif match := re.match(r"^([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
            name, dx, dy, base = match.groups()
            s_x = get_symbol(name, "x")
            s_y = get_symbol(name, "y")
            base_s_x = get_symbol(base, "x")
            base_s_y = get_symbol(base, "y")
            equations.extend([Eq(base_s_x + int(dx), s_x), Eq(base_s_y + int(dy), s_y)])

    return equations


def find_position(data: list[str], item: str) -> str:
    get_symbol = symbol_factory()
    equations = parse(data, get_symbol)
    result = solve(equations)
    return f"{result[get_symbol(item, 'x')]},{result[get_symbol(item, 'y')]}"
