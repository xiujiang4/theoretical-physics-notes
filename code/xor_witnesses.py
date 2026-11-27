"""Exact rank-two certificates for two-fibre graphs on binary groups.

Run with Python 3.8 or newer. The low bit is the first group coordinate.
Each certificate is listed as (group size, first internal set, second
internal set, cross set); an edge between labelled group elements x and y
is present when x XOR y belongs to its corresponding set.
"""
from collections import deque
from math import isqrt


def unpack(size, hex_mask):
    """Bit i of the mask indicates membership of binary group element i."""
    mask = int(hex_mask, 16)
    assert mask < 1 << size
    return [i for i in range(size) if (mask >> i) & 1]


WITNESSES = [
    (8,
     [1, 3, 4, 6, 7],
     [1, 3, 5, 6],
     [0, 1, 4, 5, 7]),
    (16,
     [1, 2, 4, 5, 6, 8, 13, 14],
     [4, 5, 9, 10, 11, 12, 13, 14, 15],
     [2, 5, 6, 7, 8, 9, 10, 12, 14]),
    (32,
     [4, 5, 7, 10, 11, 12, 13, 15, 16, 17, 19, 21, 22, 23, 24, 25, 27, 28],
     [1, 3, 4, 5, 7, 9, 12, 13, 14, 15, 18, 21, 23, 24, 26, 27, 28],
     [0, 1, 3, 4, 5, 14, 15, 16, 17, 20, 22, 23, 25, 27, 29, 30, 31]),
    (64,
     [3, 4, 5, 7, 9, 10, 12, 18, 19, 20, 22, 23, 24, 26, 28, 31,
      35, 36, 37, 38, 41, 43, 45, 46, 47, 48, 49, 56, 61, 63],
     [1, 2, 4, 6, 7, 8, 10, 11, 13, 14, 16, 17, 22, 36, 37, 38,
      39, 40, 41, 45, 46, 47, 48, 49, 50, 51, 54, 56, 58, 60, 61],
     [1, 2, 4, 5, 7, 11, 13, 14, 16, 17, 18, 20, 22, 26, 27, 28, 31,
      33, 34, 36, 37, 40, 42, 43, 44, 45, 48, 49, 50, 52, 54, 57, 58, 59, 61]),
    (128,
     unpack(128, 'b6d14c05ae6c7625e5e29a3a06ff9348'),
     unpack(128, 'c87105eb9496b5d1ead28153a56f10e2'),
     unpack(128, '9686bd21b6c0713f9687415db95c8ad1')),
]


def certify(size, first, second, cross):
    """Return the order, fibre degrees, and exact factor counts."""
    assert size > 0 and size & (size - 1) == 0
    for values in (first, second, cross):
        assert len(values) == len(set(values)) and all(0 <= x < size for x in values)
    assert 0 not in first and 0 not in second
    assert len(first) != len(second)

    reached = {0}
    queue = deque([0])
    while queue:
        vertex = queue.popleft()
        internal = first if vertex < size else second
        for neighbor in [vertex ^ s for s in internal] + [vertex ^ size ^ s for s in cross]:
            if neighbor not in reached:
                reached.add(neighbor)
                queue.append(neighbor)
    assert len(reached) == 2 * size

    factors = set()
    linear = quadratic = 0
    for index in range(size):
        def character_sum(values):
            return sum((-1) ** (bin(index & x).count('1') % 2) for x in values)

        a, b, c = map(character_sum, (first, second, cross))
        trace, determinant = a + b, a * b - c * c
        discriminant = trace * trace - 4 * determinant
        assert discriminant > 0
        root = isqrt(discriminant)
        if root * root == discriminant:
            assert (trace + root) % 2 == 0
            new_factors = {(1, -(trace + root) // 2), (1, -(trace - root) // 2)}
            assert len(new_factors) == 2
            linear += 2
        else:
            new_factors = {(1, -trace, determinant)}
            quadratic += 1
        assert factors.isdisjoint(new_factors)
        factors.update(new_factors)
    assert linear + 2 * quadratic == 2 * size
    return 2 * size, len(first) + len(cross), len(second) + len(cross), linear, quadratic


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run Python without -O to enable all certificate checks.")
    print("order degree_0 degree_1 distinct_linear distinct_irreducible_quadratic")
    for witness in WITNESSES:
        print(*certify(*witness))
