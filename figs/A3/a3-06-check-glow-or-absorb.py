"""A3, Chapter 6, fig:flm-check-glow. A table to fill in: which way serves for sodium, calcium and zinc in a flame."""

from _a3 import page
from _a3_06 import CALCIUM, grid, step
from _a3_numbers import SODIUM, ZINC

from chb.figlib import WIDE, figure

H = 1.35
ROWS = [(n, f"{nm:.1f} nm", f"{step(nm):.2f} eV", "", "") for n, nm in (("sodium", sum(SODIUM) / 2), ("calcium", CALCIUM), ("zinc", ZINC))]
assert [r[2] for r in ROWS] == ["2.10 eV", "2.93 eV", "5.80 eV"]


@figure("a3-06-check-glow-or-absorb", size=(WIDE, H), kind="drawing",
        alt=f"A table with three rows. Sodium has its line at {ROWS[0][1]} and a step of {ROWS[0][2]}, calcium at {ROWS[1][1]} and {ROWS[1][2]}, zinc at {ROWS[2][1]} and {ROWS[2][2]}. "
            "The two columns for glow and absorption are empty.")
def table(c):
    page(c, WIDE, H)
    grid(c, 0.2, 3.1, (2.1, 2.2, 2.0, 1.9, 2.2), [("element", "line", "step", "glow?", "absorb?"), *ROWS], h=0.7)
