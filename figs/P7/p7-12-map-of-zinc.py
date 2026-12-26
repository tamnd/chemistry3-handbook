"""P7, Chapter 12, fig:pou-map-of-zinc. Three borders and one that is missing."""

from _p7 import page
from _p7_12 import ION_FILL, METAL_FILL, WATER, ZINC_LEAN, ZINC_LEVEL, ZINC_UP, S, field, form, paper, say, tint, water

from chb.figlib import FULL, figure


@figure("p7-12-map-of-zinc", size=(FULL, 3.1), kind="graph",
        alt="The map of zinc, potential from -1.4 to 1.4 volts. Below -0.94 volts zinc is safe. Above it, left of pH 8.77, the ion Zn2+: dissolves. Right of pH 8.77 zinc oxide: skin. Its "
            "border with the metal falls with the pH. The lower line of water lies far above the metal.")
def zinc(c):
    page(c, FULL, 3.1)
    f = paper(c, (1.5, 1.2, 12.9, 6.9), y=(-1.4, 1.4), yt=(-1, -0.5, 0, 0.5, 1))
    p, q, up = (ZINC_UP, ZINC_LEVEL), (14, ZINC_LEAN - 14 * S), (ZINC_UP, 1.4)
    field(c, f, [(0, -1.4), (0, ZINC_LEVEL), p, q, (14, -1.4)], METAL_FILL)
    field(c, f, [(0, ZINC_LEVEL), p, up, (0, 1.4)], ION_FILL)
    field(c, f, [p, q, (14, 1.4), up], tint("#8895A1", 0.55))
    for a, b in (((0, ZINC_LEVEL), p), (p, q), (p, up)):
        c.segment(f(*a), f(*b), width=1.5)
    water(c, f)
    form(c, f(4.4, 0.42), r"$\mathbf{Zn^{2+}}$: dissolves")
    form(c, f(11.4, 0.0), r"$\mathbf{ZnO}$: skin")
    form(c, f(4.4, -1.17), r"$\mathbf{Zn}$: safe")
    say(c, f(0.2, -0.9), "−0.940 V", pos="above right", gap=1)
    say(c, f(ZINC_UP + 0.1, 1.2), "pH 8.77", pos="right", gap=2)
    say(c, f(0.2, -0.42), "water and hydrogen", pos="right", gap=1, color=WATER)
