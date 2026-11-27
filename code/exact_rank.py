"""Print graph6 representatives of inputs with average mixing rank exactly two.

Usage: python3 exact_rank.py < candidates.g6
All computations use integers. The input must use the short, unheaded graph6
format (1 to 62 vertices) with one simple graph per line.
"""
import sys
from math import gcd


def graph6(record):
    if not record or not all(63 <= ord(char) <= 126 for char in record):
        raise ValueError("expected a nonempty short graph6 record")
    n = ord(record[0]) - 63
    if not 1 <= n <= 62 or len(record) != 1 + (n * (n - 1) // 2 + 5) // 6:
        raise ValueError("unexpected graph order or graph6 record length")
    adjacency = [[0] * n for _ in range(n)]
    bit = 0
    for j in range(1, n):
        for i in range(j):
            packed = ord(record[1 + bit // 6]) - 63
            adjacency[i][j] = adjacency[j][i] = (packed >> (5 - bit % 6)) & 1
            bit += 1
    return adjacency


def integer_rank(columns):
    """Incrementally compute rational column rank using integer elimination."""
    basis = {}
    for column in columns:
        current = column.copy()
        for i, value in enumerate(current):
            if not value:
                continue
            if i not in basis:
                basis[i] = current
                break
            pivot = basis[i]
            common = gcd(pivot[i], value)
            left = pivot[i] // common
            right = value // common
            for j in range(i, len(current)):
                current[j] = left * current[j] - right * pivot[j]
            # Dividing by the gcd controls coefficient growth and preserves rank.
            common = 0
            for entry in current[i + 1:]:
                common = gcd(common, entry)
            if common > 1:
                for j in range(i + 1, len(current)):
                    current[j] //= common
    return len(basis)


def mixing_rank(adjacency):
    """Compute the dimension of the diagonal image of the symmetric commutant."""
    n = len(adjacency)
    pairs = [(i, j) for j in range(n) for i in range(j)]
    # The upper triangle represents the skew-symmetric commutator AX-XA.
    # For the off-diagonal domain basis X = E_uv + E_vu, its entries are:
    off_diagonal = [
        [
            adjacency[i][u] * (j == v) + adjacency[i][v] * (j == u)
            - (i == u) * adjacency[v][j] - (i == v) * adjacency[u][j]
            for i, j in pairs
        ]
        for u, v in pairs
    ]
    # The remaining symmetric basis elements are X = E_uu.
    diagonal = [
        [adjacency[i][u] * (j == u) - (i == u) * adjacency[u][j] for i, j in pairs]
        for u in range(n)
    ]
    return n - integer_rank(off_diagonal + diagonal) + integer_rank(off_diagonal)


def main():
    total = hits = 0
    for line in sys.stdin:
        record = line.strip()
        adjacency = graph6(record)
        total += 1
        if mixing_rank(adjacency) == 2:
            hits += 1
            print(record, flush=True)
    print(f"integer check: {total} inputs, {hits} rank-two graphs", file=sys.stderr)


if __name__ == "__main__":
    main()
