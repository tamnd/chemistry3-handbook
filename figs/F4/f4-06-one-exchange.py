"""F4, Chapter 6, fig:dep-one. One exchange of two neighbours gives the mirror image. The page itself is the mirror."""

from _f4_06 import ALANINE, bond, hand, page

from chb.figlib import FULL, figure, tint

START = {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (242, "w"), "H": (298, "h")}
AFTER = {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (298, "h"), "H": (242, "w")}


@figure("f4-06-one-exchange", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="At the left L-alanine with NH2 on the full wedge and H on the broken one. An arrow with the words exchange NH2 and "
            "H leads to a drawing with H on the full wedge and NH2 on the broken one. At the right both molecules from the "
            "edge of the page: the page is a mirror between the N of one and the N of the other.")
def one_exchange(c):
    page(c, FULL, 2.2)
    hand(c, (1.75, 3.35), START, want="L", size=1.05, stress=("NH2", "H"))
    c.arrow((3.45, 3.15), (4.75, 3.15), color="accent")
    c.text((4.1, 3.55), "exchange")
    c.text((4.1, 2.7), "NH₂ and H")
    hand(c, (6.45, 3.35), AFTER, want="D", size=1.05, stress=("NH2", "H"))
    x, y = 11.0, 2.45
    c.path([(x - 0.06, y - 1.5), (x + 0.06, y - 1.5), (x + 0.06, y + 1.75), (x - 0.06, y + 1.75)], color=None, closed=True,
           fill=tint("accent", 0.6), layer=0)
    for s, one, two in ((-1, "NH2", "H"),):
        for dy, a, b in ((0.75, one, two), (-0.85, two, one)):
            o = (x, y + dy)
            hand(c, o, {a: (180, "-"), b: (0, "-")}, size=1.0, names=ALANINE, color=None)
            c.circle(o, 0.07, n=16, fill="ink")
    bond(c, (x, y + 0.6), (x, y - 0.7), "-", color="light", line=0.4)
    c.text((x, 4.75), "the page from its edge", color="mutedtext")
    c.text((x - 1.35, y - 1.45), "your side", color="mutedtext")
    c.text((x + 1.35, y - 1.45), "far side", color="mutedtext")
    c.text((1.75, 1.0), "L-alanine", color="mutedtext")
    c.text((6.45, 1.0), "its mirror image", color="mutedtext")
