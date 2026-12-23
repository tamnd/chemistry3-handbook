"""A2, Chapter 6, fig:cnm-lab-fold. Pentan-3-one on a sheet of thin paper: drawn, folded in the middle and opened again with the kinds."""

from _a2 import GREY, page, tint
from _a2_06 import disc, words

from chb.figlib import FULL, figure

H = 2.1
B = 0.85
AT = ((-1.73, 0.0), (-0.87, -0.5), (0.0, 0.0), (0.87, -0.5), (1.73, 0.0))
KIND = (0, 1, 2, 1, 0)


def chain(c, x, y, atoms, kinds=False, colour="ink"):
    p = [(x + B * AT[k][0], y + B * AT[k][1]) for k in atoms]
    c.path(p, width=1.2, color=colour)
    if 2 in atoms:
        for d in (-0.05, 0.05):
            c.segment((x + d, y + 0.02), (x + d, y + 0.62), width=1.0, color=colour)
        c.text((x, y + 0.82), r"\strut O", color=colour)
    if kinds:
        for k, q in zip(atoms, p, strict=True):
            disc(c, *q, KIND[k])


@figure("a2-06-lab-fold-paper", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three sheets of thin paper. On the first the zigzag of pentan-3-one with its C=O in the middle. The second is folded in the middle, and the two halves lie on each other. "
            "The third is open again, with the crease and the letters a, b, c, b, a on the carbon atoms.")
def fold(c):
    page(c, FULL, H)
    y0, y1, y = 1.0, 4.9, 2.7
    for x in (2.2, 11.2):
        c.polygon([(x - 2.0, y0), (x + 2.0, y0), (x + 2.0, y1), (x - 2.0, y1)], color=GREY, width=0.9, fill=tint(GREY, 0.96))
    chain(c, 2.2, y, range(5))
    x = 7.7                                                                    # the folded sheet: the right half lies behind the left one
    c.polygon([(x - 1.85, y0 + 0.15), (x, y0), (x, y1), (x - 1.85, y1 + 0.15)], color=GREY, width=0.9, fill=tint(GREY, 0.9))
    c.polygon([(x - 2.0, y0), (x, y0), (x, y1), (x - 2.0, y1)], color=GREY, width=0.9, fill=tint(GREY, 0.96))
    chain(c, x + 0.05, y + 0.08, (0, 1), colour="muted")
    chain(c, x, y, (0, 1))
    c.segment((x - 0.87 * B, y - 0.5 * B), (x, y), width=1.2)
    c.segment((x - 0.05, y + 0.02), (x - 0.05, y + 0.62), width=1.0)
    c.text((x - 0.25, y + 0.82), r"\strut O")
    c.segment((11.2, y0), (11.2, y1), color="muted", width=0.9, dash="dashed")
    chain(c, 11.2, y, range(5), kinds=True)
    c.arrow((4.45, y), (5.35, y), width=1.2)
    c.arrow((8.0, y), (8.95, y), width=1.2)
    for u, w in ((2.2, "drawn"), (6.7, "folded"), (11.2, "opened: 3 colours")):
        words(c, u, 0.4, w)
