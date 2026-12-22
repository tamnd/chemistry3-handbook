"""Shared by the graphs of the home lab of P2, Chapter 6: the simulated glasses, and the empty rows for the reader."""

import os

from _p2_06 import ROOT

from chb.figlib import physics as pl

_all = pl.read_table(os.path.join(ROOT, "sims", "P2", "vitamin-c-clock", "out", "readings-simulated.csv"))
SCATTER = 0.10                                         # the random scatter of each simulated time


def glasses(*numbers):
    """The rows of these glasses, as a table with one array for each column, and the two rates in mmol/(L s)."""
    keep = [list(_all["glass"]).index(n) for n in numbers]
    out = {k: v[keep] for k, v in _all.items()}
    for law in ("2019", "2025"):
        out["r" + law] = (out["c0_mM"] - out["b0_mM"]) / out[f"simulated_{law}_reading_s"]
    return out


def own_row(c, x0, x1, y, h, numbers, words):
    """Two rows below a graph: the numbers of the glasses, and empty boxes for the times of the reader."""
    w = (x1 - x0) / len(numbers)
    for i, n in enumerate(numbers):
        c.label((x0 + (i + 0.5) * w, y + 1.5 * h), str(n), pos="center")
    for i in range(len(numbers) + 1):
        c.segment((x0 + i * w, y), (x0 + i * w, y + 2 * h), color="muted", width=0.5)
    for j in range(3):
        c.segment((x0, y + j * h), (x1, y + j * h), color="muted", width=0.5)
    for j, word in enumerate(words):
        c.text((x0, y + (1.5 - j) * h), word, pos="left", gap=3)
