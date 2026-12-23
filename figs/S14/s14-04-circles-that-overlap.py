"""S14, Chapter 4, fig:shr-circles-that-overlap. H2, Cl2 and HCl, with a circle for the outer shell of each atom."""

from _s14_04 import CL2, H2, HCL, page, rings, words
from chb.figlib import WIDE, figure

THREE = [(H2, 1.2, r"$\mathrm{H_2}$", "2 and 2"), (CL2, 4.75, r"$\mathrm{Cl_2}$", "8 and 8"), (HCL, 8.85, r"$\mathrm{HCl}$", "2 and 8")]
assert [(d.around(0), d.around(1)) for d, *_ in THREE] == [(2, 2), (8, 8), (2, 8)]


@figure("s14-04-circles-that-overlap", size=(WIDE, 1.35), kind="drawing",
        alt="Three molecules, each with two circles that overlap, and one pair of dots in the overlap. H2: 2 and 2 dots in the circles. "
            "Cl2: 8 and 8, with three lone pairs at each atom. HCl: 2 at H and 8 at Cl.")
def overlap(c):
    page(c, WIDE, 1.35)
    for d, x, name, n in THREE:
        rings(c, d, (x, 2.2), big=0.8, small=0.55, over=0.4)
        mid = x + (0.8 if d is not H2 else 0.55) - 0.21 - (0.25 if d is HCL else 0)
        words(c, (mid, 1.0), name)
        words(c, (mid, 0.42), n, colour="muted", size="footnotesize")
