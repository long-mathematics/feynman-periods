"""Exact local rank-word tests, exhaustive for binary matroids of size <= 5."""
from itertools import permutations, product
from collections import Counter


def ranks(columns):
    span = [frozenset([0])]
    for e in columns:
        span += [s | {x ^ e for x in s} for s in span]
    return tuple(len(s).bit_length()-1 for s in span)


def relabelings(n):
    for order in permutations(range(n)):
        perm = [0]
        for j in order:
            perm += [x | (1 << j) for x in perm]
        yield perm


def word_counts(table, perms):
    result = Counter()
    for p in perms:
        last = word = 0
        for j in range(1, len(p).bit_length()):
            current = table[p[(1 << j)-1]]
            word = 2*word + current - last
            last = current
        result[word] += 1
    return result


def certify(n, r):
    # Any representation has a basis that can be sent to the first r unit vectors.
    perms = list(relabelings(n))
    tables = set()
    for tail in product(range(1 << r), repeat=n-r):
        t = ranks(tuple(1 << j for j in range(r)) + tail)
        tables.add(min(tuple(t[i] for i in perm) for perm in perms))
    # Fraction-free elimination over Z. Every row must acquire its own pivot.
    pivots = {}
    for row in sorted(tables):
        v = word_counts(row, perms)
        for j, u in pivots.items():
            if v[j]:
                v = Counter({k: v[k]*u[j] - v[j]*u[k] for k in v.keys() | u.keys()})
        i = min((k for k in v if v[k]), default=None)
        assert i is not None
        pivots[i] = v
    return len(tables)


def obstruction():
    perms = list(relabelings(6))
    total = Counter()
    num = den = 1
    for sizes, factor in [((3,3),1), ((4,1,1),1), ((2,2,2),1),
                          ((4,2),-1), ((3,2,1),-2)]:
        t = ranks([j for j,m in enumerate(sizes,1) for _ in range(m)])
        for word, number in word_counts(t,perms).items():
            total[word] += factor*number
        bases = sum(r == 2 and m.bit_count() == 2 for m,r in enumerate(t))
        if factor > 0:
            num *= bases**factor
        else:
            den *= bases**(-factor)
    assert all(x == 0 for x in total.values()) and 242*num == 243*den
    print("Six-element relation verified. Basis-count product ratio 243/242.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for n in range(1,6):
        print(n, [certify(n, r) for r in range(n+1)])
    obstruction()
