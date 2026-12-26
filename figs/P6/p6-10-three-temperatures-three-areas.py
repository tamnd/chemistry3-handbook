"""P6, Chapter 10, fig:vir-three-areas. Hole and hill at 100, 403 and 700 K on one scale."""

from _p6_10 import FULL, SMALL, areas, graph, hole_and_hill, page, words

from chb.figlib import figure


@figure("p6-10-three-temperatures-three-areas", size=(FULL, 2.8), kind="graph",
        alt="Three graphs side by side with the same scale. At 100 kelvin the hill is far higher and larger than the hole. At "
            "403 kelvin the two have the same area. At 700 kelvin the hill is low, and the hole wins.")
def fig(c):
    page(c, FULL, 2.8)
    for i, (t, s) in enumerate(((100, "hill wins"), (403.3, "equal"), (700, "hole wins"))):
        x = 1.5 + 4.05 * i
        f = graph(c, (x, 1.3, x + 3.5, 5.6), (0, 0.9), (-0.12, 0.38), (0, 0.3, 0.6, 0.9), (-0.1, 0, 0.1, 0.2, 0.3) if i == 0 else (), "distance $r$ / nm", "$f(r)\\,r^2$ / nm²" if i == 0 else "")
        hole_and_hill(c, f, t, 0.9, width=1.5, step=0.12)
        hole, hill = areas(t)
        assert (hole < hill - 50, abs(hole - hill) < 0.1, hole > hill + 10)[i]
        words(c, x + 2.5, 5.2, f"{t:.0f} K")
        words(c, x + 2.5, 4.75, s, size=SMALL)
