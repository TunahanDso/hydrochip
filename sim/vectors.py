"""Generate deterministic RTL differential tests. Emit config, valid, sum and carry masks."""
from random import Random


def vectors(seed=20261230):
    rng = Random(seed)
    for _ in range(256):
        signals = [0xaa, 0xcc, 0xf0]
        word = 0
        for n in range(6):
            a, b = (rng.randrange(len(signals)) for _ in range(2))
            op = rng.randrange(2)
            x, y = signals[a], signals[b]
            signals.append(x ^ y if op else 255 ^ (x & y))
            word |= (64 * op + 8 * a + b) << (7 * n)
        lo, hi = rng.randrange(9), rng.randrange(9)
        yield word | lo << 42 | hi << 46, 1, signals[lo], signals[hi]

    # Inject every unencodable dependency and output index in isolation.
    for n in range(6):
        for offset in (0, 3):
            for ref in range(3 + n, 8):
                yield ref << (7*n + offset), 0, 0, 0
    for offset in (42, 46):
        for ref in range(9, 16):
            yield ref << offset, 0, 0, 0


if __name__ == '__main__':
    for w, valid, lo, hi in vectors():
        print(f'{w:013x} {valid} {lo:02x} {hi:02x}')
