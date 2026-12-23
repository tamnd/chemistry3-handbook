"""S13, Chapter 7, fig:roo-order-as-a-path. The order of filling, read along the rows of the table."""

from _s13 import page
from _s13_07 import SUB

from chb.figlib import FULL, elements, figure, tint
from chb.figlib.ptable import cell

SPANS = (("1s", "H", "He"), ("2s", "Li", "Be"), ("2p", "B", "Ne"), ("3s", "Na", "Mg"), ("3p", "Al", "Ar"), ("4s", "K", "Ca"), ("3d", "Sc", "Zn"),
         ("4p", "Ga", "Kr"))


@figure("s13-07-order-as-a-path", size=(FULL, 1.95), kind="periodic-table",
        alt="The first four rows of the periodic table, coloured by the subshell that fills. Arrows run through each row from left to right. Row 1 is "
            "1s, with helium set beside hydrogen. Row 2 is 2s and 2p. Row 3 is 3s and 3p. Row 4 is 4s, then 3d, then 4p.")
def path(c):
    page(c, FULL, 1.95)
    w, h = 0.69, 1.02
    place = lambda s: ((2.0, -1.0) if s == "He" else cell(s))  # noqa: E731
    at = lambda q: (0.25 + w * q[0], 0.62 + h * (q[1] + 4))  # noqa: E731
    for name, a, b in SPANS:
        colour = SUB[name[1]]
        lo, hi = elements.element(a).number, elements.element(b).number
        for z in range(lo, hi + 1):
            s = elements.SYMBOLS[z - 1]
            x, y = at(place(s))
            c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], closed=True, color="white", width=1.0,
                   fill=tint(colour, 0.8), layer=0)
            c.label((x, y + 0.27), rf"\mathrm{{{s}}}", pos="center", size="footnotesize", tick=True)
        (x0, y0), (x1, _) = at(place(a)), at(place(b))
        c.arrow((x0 - 0.22, y0 - 0.2), (x1 + 0.25, y0 - 0.2), color=colour, width=1.6)
        c.label(((x0 + x1) / 2, y0 - 0.19), rf"{name[0]}\mathrm{{{name[1]}}}", pos="center", halo=True, color=colour)
    c.text((2.0, at((1, -1))[1]), "He stands here for this figure only", pos="right", size="footnotesize", color="mutedtext")
