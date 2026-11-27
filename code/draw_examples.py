"""Render the nine verified examples. Requires matplotlib and NetworkX.

Run python3 draw_examples.py from any directory. Edge lists always come from
rank_two.g6. The hand-chosen coordinates specify the drawing geometry only.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patheffects
import networkx as nx


DIRECTORY = Path(__file__).resolve().parent


def path_positions(order):
    return {v: (x - (len(order) - 1) / 2, 0) for x, v in enumerate(order)}


def ladder_positions(top, bottom):
    return {
        v: (x - (len(row) - 1) / 2, y)
        for row, y in [(top, 0.49), (bottom, -0.49)]
        for x, v in enumerate(row)
    }


def rectangle(corners, half_width, half_height):
    """Take corners in NW, NE, SE, SW order."""
    return dict(zip(corners, [
        (-half_width, half_height), (half_width, half_height),
        (half_width, -half_height), (-half_width, -half_height),
    ]))


def panels():
    across = rectangle([0, 2, 1, 3], .78, .64)
    # The diamond uses a horizontal common edge shared by two triangles.
    diamond = {0: (0, .72), 1: (0, -.72), 2: (-1, 0), 3: (1, 0)}
    six_complement = {
        0: (-.80, .38), 4: (.80, .38), 1: (.80, -.38), 5: (-.80, -.38),
        2: (0, .83), 3: (0, -.83),
    }
    # Nested rectangles give a crossing-free layout of the diamond prism.
    prism = {
        **rectangle([0, 3, 7, 4], 1.40, .78),
        **rectangle([6, 1, 5, 2], .67, .35),
    }
    eight_complement = {
        **rectangle([0, 6, 1, 7], 1.47, .88),
        **rectangle([2, 4, 3, 5], .58, .31),
    }
    return {
        "BW": ("Path $P_3$", path_positions([0, 2, 1]), nx.path_graph(3)),
        "CU": ("Path $P_4$", path_positions([2, 0, 3, 1]), nx.path_graph(4)),
        "C]": ("Cycle $C_4$", across, nx.cycle_graph(4)),
        "C^": ("Diamond $K_4-e$", diamond, nx.diamond_graph()),
        "EEj_": ("3-rung ladder", ladder_positions([3, 0, 4], [1, 5, 2]), nx.ladder_graph(3)),
        "EQzO": ("Complement of the 3-rung ladder", six_complement, nx.complement(nx.ladder_graph(3))),
        "G?ovD_": ("4-rung ladder", ladder_positions([4, 0, 7, 3], [1, 6, 2, 5]), nx.ladder_graph(4)),
        "GEhf`w": ("Diamond prism", prism, nx.cartesian_product(nx.diamond_graph(), nx.path_graph(2))),
        "GQzVvg": ("Complement of the 4-rung ladder", eight_complement, nx.complement(nx.ladder_graph(4))),
    }


def main():
    layouts = panels()
    records = (DIRECTORY / "rank_two.g6").read_text().splitlines()
    if len(records) != 9 or set(records) != set(layouts):
        raise ValueError("the figure expects the nine representatives from the census")
    figure, axes = plt.subplots(3, 3, figsize=(11.1, 7.6), facecolor="white")
    figure.subplots_adjust(left=.035, right=.965, bottom=.05, top=.90, hspace=.32, wspace=.07)
    figure.text(.5, .961, "Connected graphs with average mixing rank two",
                ha="center", va="center", fontsize=20, color="#152e38", weight="semibold")
    figure.text(.5, .922, "All nine isomorphism classes on at most ten vertices",
                ha="center", va="center", fontsize=11, color="#425c66")

    for ax, record in zip(axes.flat, records):
        title, positions, named_graph = layouts[record]
        graph = nx.from_graph6_bytes(record.encode("ascii"))
        if set(positions) != set(graph) or not nx.is_isomorphic(graph, named_graph):
            raise ValueError(f"invalid layout or graph name for {record}")
        ax.set_aspect("equal")
        ax.set_xlim(-1.67, 1.67)
        ax.set_ylim(-1.45, 1.03)
        ax.set_axis_off()
        for u, v in graph.edges():
            x, y = zip(positions[u], positions[v])
            edge, = ax.plot(x, y, color="#345963", linewidth=1.85,
                            solid_capstyle="round", zorder=1)
            # White clearance makes crossings visibly distinct from vertices.
            edge.set_path_effects([patheffects.withStroke(linewidth=4.1, foreground="white")])
        xs, ys = zip(*(positions[v] for v in graph))
        ax.scatter(xs, ys, s=56, facecolors="#006e71", edgecolors="white",
                   linewidths=.85, zorder=2)
        ax.text(0, -1.14, title, ha="center", va="center",
                color="#152e38", weight="semibold", fontsize=10.8)
        ax.text(0, -1.40, f"{graph.number_of_nodes()} vertices  ·  {graph.number_of_edges()} edges",
                ha="center", va="center", fontsize=9.2, color="#42616a")
    figure.savefig(DIRECTORY / "rank_two_examples.png", dpi=180, facecolor="white")
    plt.close(figure)


if __name__ == "__main__":
    main()
