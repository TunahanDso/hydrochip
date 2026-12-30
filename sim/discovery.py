"""Finite semantic BFS over acyclic two-input Boolean networks.

Each node carries its complete truth table (bit i = value on input assignment i).
State deduplication is valid for *reachable functions*, not physical cost.
The search minimizes abstract node additions under this model, not physical area.
"""
from collections import deque
from dataclasses import dataclass
from itertools import combinations_with_replacement
from typing import Optional

MASK = 0b1111
INPUTS = (0b1010, 0b1100)  # assignments (a,b)=(0,0),(1,0),(0,1),(1,1)


def nand(a: int, b: int) -> int:
    return (~(a & b)) & MASK


@dataclass(frozen=True)
class Node:
    value: int
    op: str
    a: int
    b: int


@dataclass(frozen=True)
class Genome:
    name: str
    table: int
    nodes: tuple[Node, ...]

    def evaluate(self, a: int, b: int) -> int:
        return ((~a & ~b & MASK) if self.table & 1 else 0) | (
            (a & ~b & MASK) if self.table & 2 else 0
        ) | ((~a & b & MASK) if self.table & 4 else 0) | (
            (a & b) if self.table & 8 else 0
        )


@dataclass(frozen=True)
class Result:
    goal: int
    nodes: tuple[Node, ...]
    expanded: int
    generated: int

    @property
    def abstract_nodes(self) -> int:
        return len(self.nodes)


def search(goal: int, max_nodes: int = 6, macros: tuple[Genome, ...] = ()) -> Optional[Result]:
    if not 0 <= goal <= MASK or max_nodes < 0:
        raise ValueError("invalid finite goal or resource bound")
    for g in macros:
        if not verify(Result(g.table, g.nodes, 0, 0)):
            raise ValueError("unverified genome")
    queue = deque([(INPUTS, ())])
    seen = {frozenset(INPUTS)}
    expanded = generated = 0
    while queue:
        values, nodes = queue.popleft()
        expanded += 1
        if goal in values:
            return Result(goal, nodes, expanded, generated)
        if len(nodes) >= max_nodes:
            continue
        for a, b in combinations_with_replacement(values, 2):
            candidates = [("NAND", nand(a, b))]
            for g in macros:
                candidates.append((g.name, g.evaluate(a, b)))
                if a != b:
                    candidates.append((g.name + ":swap", g.evaluate(b, a)))
            for op, v in candidates:
                generated += 1
                if v in values:
                    continue
                next_values = values + (v,)
                key = frozenset(next_values)
                if key in seen:
                    continue
                seen.add(key)
                queue.append((next_values, nodes + (Node(v, op, a, b),)))
    return None


def verify(result: Result, macros: tuple[Genome, ...] = ()) -> bool:
    """Independent scalar evaluation for all four assignments; no samples."""
    macro_map = {g.name: g for g in macros}
    for i in range(4):
        values = {INPUTS[0]: i & 1, INPUTS[1]: (i >> 1) & 1}
        for n in result.nodes:
            if n.a not in values or n.b not in values or n.value in values:
                return False
            a, b = values[n.a], values[n.b]
            if n.op == "NAND":
                out = 1 - (a & b)
            else:
                name, _, swap = n.op.partition(":")
                g = macro_map.get(name)
                if not g or (swap and swap != "swap"):
                    return False
                if swap:
                    a, b = b, a
                out = (g.table >> (a | (b << 1))) & 1
            if out != ((n.value >> i) & 1):
                return False
            values[n.value] = out
        if values.get(result.goal) != ((result.goal >> i) & 1):
            return False
    return True


def learn(name: str, result: Result) -> Genome:
    if not name or name == "NAND" or ":" in name or not verify(result):
        raise ValueError("invalid or unverified primitive genome")
    return Genome(name, result.goal, result.nodes)
