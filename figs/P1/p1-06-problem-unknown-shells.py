"""P1, Chapter 6, fig:orb-problem-unknown-shells. 1000 places in one unknown orbital of hydrogen (2s), counted in shells of 50 pm.
Each place is drawn by chance with a fixed seed; the numbers over the columns are those of the problem."""

import random

import numpy as np
from _p1_06d import GRID, NODES, inside

from chb import orbitals
from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BIN, SEED = 50, 21
_w = np.cumsum((GRID * orbitals.radial(2, 0, GRID / 52.9177)) ** 2)
_rnd = random.Random(SEED)
PLACES = [float(GRID[int(np.searchsorted(_w, _rnd.random() * _w[-1]))]) for _ in range(1000)]
COUNT = [sum(1 for r in PLACES if BIN * k <= r < BIN * (k + 1)) for k in range(12)]
FAR = 1000 - sum(COUNT)
assert max(abs(sum(COUNT[:k]) / 1000 - inside(2, 0, BIN * k)) for k in range(1, 13)) < 0.04
assert COUNT[2] < COUNT[0] and COUNT[1] < COUNT[0] and 100 < NODES[2, 0][0] < 110, COUNT
assert (COUNT, FAR) == ([25, 22, 11, 70, 158, 180, 168, 137, 97, 52, 29, 29], 22), (COUNT, FAR)


@figure("p1-06-problem-unknown-shells", size=(FULL, 2.4), kind="graph", aspect="auto",
        alt="Twelve columns: how many of 1000 dots lie in each shell of 50 picometres, from 0 to 600. The numbers are "
            + ", ".join(map(str, COUNT)) + f". Beyond 600 there are {FAR}.")
def unknown(c):
    f = ph.Frame(c, (0, 600), (0, 200), box=(0, 0, 12.4, 4.2))
    for k, n in enumerate(COUNT):
        c.polygon([f(BIN * k + 3, 0), f(BIN * k + 47, 0), f(BIN * k + 47, n), f(BIN * k + 3, n)], fill="#BFD0F7", color="#1D4ED8", width=0.8)
        c.text(f(BIN * k + 25, n), str(n), pos="above", gap=2, size="footnotesize")
    f.axes("", "", xticks=tuple(range(0, 601, 100)), yticks=(0, 50, 100, 150))
    c.text((6.2, -0.45), "distance from the nucleus in pm", pos="below", gap=3, size="footnotesize")
    c.text((0, 4.45), "dots in a shell of 50 pm, of 1000", pos="above right", gap=3, size="footnotesize")
