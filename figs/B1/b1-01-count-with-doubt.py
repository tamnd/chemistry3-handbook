"""B1, Chapter 1, fig:cel-doubt. The count of the proteins with the range that each input leaves open."""

from _b1 import PROTEIN, STRUT, page, tint
from _b1_01 import COUNT
from _b1_numbers import CELL

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

N = COUNT["protein"] / 1e6
DRY_PG = CELL["mass"] * (1 - CELL["water"])
ROWS = [(("mass of the cell", "dry, 0.15 to 0.87 pg"), N * 0.15 / DRY_PG, N * 0.87 / DRY_PG),
        (("shares of water and protein", "30 percent up or down"), 0.7 * N, 1.3 * N),
        (("mass of a mean protein", "20 percent up or down"), N / 1.2, N / 0.8),
        (("estimate of the book", "2 to 4 million"), 2.0, 4.0)]
assert abs(N - 3.01) < 0.01 and abs(ROWS[0][1] - 1.5) < 0.01 and abs(ROWS[0][2] - 8.73) < 0.01
X0, STEP = 5.0, 0.74                                  # the place of 0, and cm for one million


@figure("b1-01-count-with-doubt", size=(FULL, 2.2), kind="graph",
        alt="Four rows with a dot at 3.0 million proteins and a bar for the range. Mass of the cell: 1.5 to 8.7 million. Shares of water and protein: 2.1 to 3.9 million. Mass of a mean protein: 2.5 to 3.8 million. Estimate of the book: 2 to 4 million.")
def f(c):
    page(c, FULL, 2.2)
    low, high = 0.95, 5.45
    for k in range(10):
        x = X0 + STEP * k
        c.segment((x, low), (x, high), color="light", width=0.6, layer=BACK)
        c.label((x, low), str(k), pos="below", tick=True)
    c.segment((X0, low), (X0 + 9 * STEP, low), width=0.8)
    c.segment((X0 + STEP * N, low), (X0 + STEP * N, high), color=PROTEIN, width=0.8, dash="dashed")
    for k, (words, a, b) in enumerate(ROWS):
        y = high - 0.6 - 1.08 * k
        p, q = X0 + STEP * a, X0 + STEP * b
        c.rounded_rect(p, y - 0.17, q, y + 0.17, 0.08, fill=tint(PROTEIN, 0.7), color=PROTEIN, width=0.8)
        c.circle((X0 + STEP * N, y), 0.12, fill=PROTEIN, color=None)
        c.text((q + 0.12, y), STRUT + f"{a:.1f} to {b:.1f}", pos="right", gap=0, halo=True)
        c.text((X0 - 0.25, y + 0.2), STRUT + words[0], pos="left", gap=0)
        c.text((X0 - 0.25, y - 0.22), STRUT + words[1], pos="left", color="mutedtext", gap=0)
    c.text((X0 + 4.5 * STEP, 0.2), STRUT + "proteins in one cell, in millions", color="mutedtext")
