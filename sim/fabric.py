"""P1: exact two-output search on three bits and placement on six tiles."""
from collections import deque
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import json
from sim.discovery import search, learn

INPUTS = (170, 204, 240)
GOAL = tuple(sum(((i.bit_count() >> j) & 1) << i for i in range(8)) for j in range(2))
STORE = Path('experiments/generated')
XOR = learn("xor", search(6))


def distance(a, b):
    return abs(a % 3 - b % 3) + abs(a // 3 - b // 3)


def place(nodes, outputs, radius):
    for slots in permutations(range(6), len(nodes)):
        if all(k < 3 or distance(slots[k-3], slots[i]) <= radius
               for i, (_, a, b) in enumerate(nodes) for k in (a, b)):
            return dict(nodes=nodes, slots=slots, outputs=outputs, radius=radius)
    return None


def discover(goal=GOAL, budget=5, radius=2):
    if not 0 <= budget <= 6 or not 0 <= radius <= 3:
        raise ValueError("fabric bounds")
    queue = deque([(INPUTS, ())])
    seen = {frozenset(INPUTS)}
    count = 0
    while queue:
        values, nodes = queue.popleft()
        count += 1
        if all(t in values for t in goal):
            cfg = place(nodes, tuple(values.index(t) for t in goal), radius)
            if cfg:
                return dict(cfg, states=count)
        if len(nodes) == budget:
            continue
        for i, j in combinations_with_replacement(range(len(values)), 2):
            a, b = values[i], values[j]
            for op, value in enumerate((255 ^ (a & b), a ^ b)):
                key = frozenset(values + (value,))
                if key not in seen:
                    seen.add(key)
                    queue.append((values + (value,), nodes + ((op, i, j),)))
    return None


def check(cfg, goal=GOAL):
    slots, nodes = cfg['slots'], cfg['nodes']
    if (len(slots) != len(nodes) or len(set(slots)) != len(slots)
            or any(type(s) != int or s not in range(6) for s in slots)
            or cfg['radius'] not in range(4) or len(cfg['outputs']) != len(goal)):
        raise ValueError("invalid resource allocation")
    for x in range(8):
        v = [(x >> k) & 1 for k in range(3)]
        for n, (op, a, b) in enumerate(nodes):
            if op not in (0, 1) or any(k not in range(len(v)) or
                    (k >= 3 and distance(slots[k-3], slots[n]) > cfg['radius']) for k in (a, b)):
                raise ValueError("illegal route or operator")
            p, q = v[a], v[b]
            if op:
                local = {10:p, 12:q}
                for gate in XOR.nodes:
                    local[gate.value] = 1 - (local[gate.a] & local[gate.b])
                v.append(local[XOR.table])
            else:
                v.append(1 - (p & q))
        if any(k not in range(len(v)) or v[k] != ((t >> x) & 1)
               for k, t in zip(cfg['outputs'], goal)):
            raise ValueError("counterexample at input %d" % x)
    return True


def pack(cfg, goal=GOAL):
    check(cfg, goal)
    word = 0
    for i, (op, a, b) in enumerate(cfg['nodes']):
        word |= (op*64 + a*8 + b) << (7*i)
    return word | (cfg['outputs'][0] << 42) | (cfg['outputs'][1] << 46)


if __name__ == '__main__':
    results = {}
    for name, goal in [('adder', GOAL), ('pair', (102,136))]:
        cfg = discover(goal)
        results[name] = dict(cfg, masks=goal, word=f'{pack(cfg,goal):013x}')
    STORE.mkdir(exist_ok=True)
    (STORE/'p1.json').write_text(json.dumps(results, indent=2)+'\n')
    (STORE/'p1.hex').write_text(''.join(r['word']+'\n' for r in results.values()))
    print(results)
