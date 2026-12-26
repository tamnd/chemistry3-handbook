"""S15, Chapter 1, fig:gra-data-lab-coins. The mean masses of 80 groups of 25 coins of 1 euro (Shkedy, Aerts and Callaert, 2006)."""

import csv
from pathlib import Path

from _s15 import MARK, ONE, TWO, page

from chb.figlib import FULL, figure

DATA = Path(__file__).parents[2] / "data" / "F3" / "euro-coins-2006" / "extract" / "parts.csv"
rows = [(int(r["package"]), int(r["part"]), float(r["mean_g"])) for r in csv.DictReader(DATA.open())]
mean = sum(m for *_, m in rows) / 80
assert len(rows) == 80 and round(mean, 3) == 7.521
low, high = min(rows, key=lambda r: r[2]), max(rows, key=lambda r: r[2])
assert (low[0], round(low[2], 3)) == (3, 7.492) and (high[0], round(high[2], 3)) == (5, 7.553)


@figure("s15-01-data-lab-coins", size=(FULL, 2.6), kind="graph",
        alt="Eighty dots in eight columns with the letters A to H, ten dots in each, between 7.49 g and 7.56 g. A dashed line at 7.521 g goes through the middle of the cloud. The lowest dot is in column C, 7.492 g, and the highest in column E, 7.553 g.")
def dots(c):
    page(c, FULL, 2.6)
    left, right, base, top = 1.55, 13.3, 0.65, 6.3
    x_of = lambda package, part: left + (right - left) * ((package - 1) + (part - 0.5) / 10 * 0.86 + 0.07) / 8  # noqa: E731
    y_of = lambda m: base + (top - base) * (m - 7.485) / (7.565 - 7.485)  # noqa: E731
    c.path([(left, base), (right, base)], width=0.9)
    c.path([(left, base), (left, top)], width=0.9)
    for k in range(7):
        m = 7.49 + 0.01 * k
        c.segment((left - 0.1, y_of(m)), (left, y_of(m)), width=0.7)
        if k % 2 == 0:
            c.segment((left, y_of(m)), (right, y_of(m)), color="light", width=0.5)
            c.text((left - 0.12, y_of(m)), f"{m:.2f} g", pos="left", gap=1, size="footnotesize")
    for p in range(1, 9):
        c.text((left + (right - left) * (p - 0.5) / 8, base - 0.05), "ABCDEFGH"[p - 1], pos="below", gap=2)
        if p < 8:
            c.segment((left + (right - left) * p / 8, base), (left + (right - left) * p / 8, top), color="light", width=0.5)
    c.segment((left, y_of(mean)), (right, y_of(mean)), color=MARK, width=1.0, dash="dashed")
    for r in rows:
        end = r in (low, high)
        c.circle((x_of(*r[:2]), y_of(r[2])), 0.065 if not end else 0.085, color=TWO if not end else ONE, fill=TWO if not end else ONE, width=0.3)
    for u, v, w in ((x_of(*low[:2]) + 0.15, y_of(low[2]), 2.55), (x_of(*high[:2]) + 0.15, y_of(high[2]), 2.75), (left + 0.1, top - 0.05, 2.7)):
        c.path([(u, v - 0.19), (u + w, v - 0.19), (u + w, v + 0.2), (u, v + 0.2)], closed=True, color=None, fill="white")
    c.text((x_of(*low[:2]), y_of(low[2])), "lightest, 7.492 g", pos="right", gap=4, size="footnotesize", color=ONE)
    c.text((x_of(*high[:2]), y_of(high[2])), "heaviest, 7.553 g", pos="right", gap=4, size="footnotesize", color=ONE)
    c.text((left + 0.05, top - 0.05), "mean of the group", pos="right", gap=2, size="footnotesize", color="mutedtext")
