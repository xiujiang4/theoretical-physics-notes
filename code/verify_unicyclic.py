"""Reproduce the seven integer closed-walk witnesses in the unicyclic theorem."""

from itertools import product


def marked_cycle(a, b, m):
    """List neighbors of a cycle with a leaf at each vertex of a marked run."""
    length = (a + b) * m
    neighbors = [[(x - 1) % length, (x + 1) % length] for x in range(length)]
    for x in range(length):
        if x % (a + b) < a:
            neighbors[x].append(len(neighbors))
            neighbors.append([x])
    return neighbors


def closed_walk_count(neighbors, start, length):
    endpoints = [0] * len(neighbors)
    endpoints[start] = 1
    for _ in range(length):
        endpoints = [sum(endpoints[x] for x in adjacent) for adjacent in neighbors]
    return endpoints[start]


def main():
    # The first mismatch, indexed by the lengths of the marked and unmarked
    # runs and the number of periods. Each row gives j and the counts in
    # order of increasing vertex degree.
    expected = {
        (1, 1, 2): (4, 3, 10, 13),
        (1, 2, 1): (3, 0, 2, 2),
        (1, 2, 2): (6, 11, 30, 45),
        (2, 1, 1): (3, 0, 2, 2),
        (2, 1, 2): (4, 3, 8, 12),
        (2, 2, 1): (4, 3, 9, 14),
        (2, 2, 2): (4, 3, 7, 12),
    }
    for a, b, m in product((1, 2), repeat=3):
        length = (a + b) * m
        if length < 3:
            continue
        neighbors = marked_cycle(a, b, m)
        vertices = (length, a, 0)
        for j in range(7):
            counts = tuple(closed_walk_count(neighbors, x, j) for x in vertices)
            if counts[0] + counts[2] != 2 * counts[1]:
                row = (j, *counts)
                if row != expected[a, b, m]:
                    raise AssertionError((a, b, m, row))
                print(a, b, m, *row)
                break
        else:
            raise AssertionError(f"No witness for {(a, b, m)}")


if __name__ == "__main__":
    main()
