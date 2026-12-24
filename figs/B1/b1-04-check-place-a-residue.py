"""B1, Chapter 4, fig:pep-check-place. Four residues without names on the map for a residue with a side chain."""

from _b1 import page
from _b1_04 import bumps, ramachandran
from chb.figlib import WIDE, figure

POINTS = {"a": (-130, 140), "b": (-60, 145), "c": (80, -160), "d": (-95, -25)}


@figure("b1-04-check-place-a-residue", size=(WIDE, 3.0), kind="graph",
        alt="The map for a residue with a side chain with four points. Point a is at phi minus 130 and psi 140, in the upper left window. Point b is at minus "
            "60 and 145, in the same window. Point c is at 80 and minus 160, in the white part at the lower right. Point d is at minus 95 and minus "
            "25, in the window at the left.")
def draw(c):
    page(c, WIDE, 3.0)
    at = ramachandran(c, 2.4, 1.2, 5.75, "side")
    assert [k for k, p in POINTS.items() if bumps(*p)] == ["c"] and not bumps(*POINTS["c"], glycine=True)
    for k, p in POINTS.items():
        c.circle(at(*p), 0.09, n=30, fill="ink", color="white", width=0.6)
        c.label(at(*p), rf"\mathit{{{k}}}", pos="right", gap=5)
