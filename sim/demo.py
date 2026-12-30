"""Reproduce the P0 experiment and emit structured results."""
import json
from dataclasses import asdict
from pathlib import Path
from sim.discovery import search, verify, learn


def run() -> dict:
    # Specification vectors, not circuit recipes.
    xor = search(0b0110)
    assert xor is not None and verify(xor)
    genome = learn("G_XOR", xor)
    base = search(0b1001)
    reuse = search(0b1001, macros=(genome,))
    assert base and reuse and verify(base) and verify(reuse, (genome,))
    def row(r, macro=False):
        # Count expanded primitive gate instances, not optimized physical cells.
        physical = sum(len(genome.nodes) if n.op.startswith(genome.name) else 1 for n in r.nodes)
        return {**asdict(r), "abstract_nodes": r.abstract_nodes, "expanded_primitive_instances": physical, "verified_exhaustively": True}
    return {
        "schema": 1,
        "model": "finite 2-input Boolean truth-table semantic BFS; not RTL",
        "xor_discovery": row(xor),
        "learned_genome": asdict(genome),
        "xnor_cold": row(base),
        "xnor_warm": row(reuse, True),
        "limitations": ["one output, 2 binary inputs", "primitive instance count is not area", "no physical routing, timing, power or configuration cost", "search minimizes abstract node additions, not physical cost", "host Python is the search controller"]
    }


if __name__ == "__main__":
    data = run()
    print(json.dumps(data, indent=2))
