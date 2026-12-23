"""S15, Chapter 11, fig:bur-check-first-drop. Three glasses with six H+ each, and the OH- that come into each of them."""

from _s15 import page
from _s15_11 import glass, ion, rows, words

from chb.figlib import FULL, figure

ADDED = (("A", 4), ("B", 6), ("C", 7))


@figure("s15-11-check-first-drop", size=(FULL, 2.8), kind="particles",
        alt="Three glasses A, B and C with six hydrogen ions in each. Above glass A are four OH ions, above glass B six, above glass C seven, and an arrow goes down into each glass.")
def f(c):
    page(c, FULL, 2.8)
    for k, (name, n) in enumerate(ADDED):
        x = 2.3 + 4.43 * k
        rows(c, x, 5.95, ["OH-"] * n, 4, 0.98, 0.75, r=0.25)
        c.arrow((x, 5.1), (x, 4.1), width=1.4)
        words(c, x + 0.2, 4.7, "goes in", pos="right", gap=1)
        glass(c, x, 0.95, 3.5, 2.9, 2.4)
        rows(c, x, 2.1, ["H+"] * 6, 3, 1.0, 0.95, r=0.34)
        words(c, x, 0.45, f"glass {name}")
