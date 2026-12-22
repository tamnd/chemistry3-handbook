"""F4, Chapter 6, fig:dep-flip. The ring flips: each upright place becomes an outward one, and up stays up."""

from _f4_06 import draw_chair, page

from chb.figlib import FULL, figure


@figure("f4-06-ring-flip", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two chairs with an arrow in both directions between them. At corner 1 of the first a CH3 group is upright and up, "
            "and H is outward and down. In the second chair the CH3 at corner 1 is outward and still up, and H is upright "
            "and down.")
def ring_flip(c):
    page(c, FULL, 1.75, low=0.0)
    groups, marks = {0: {"up": "CH3", "down": "H"}}, {k: str(k + 1) for k in range(6)}
    for x, high, words in ((3.3, 0, "CH₃ up, upright"), (10.1, 1, "CH₃ up, outward")):
        draw_chair(c, (x, 2.4), groups, size=1.35, high=high, numbers=marks, colors=None, color="accent", line=1.2)
        c.text((x, 0.4), words)
    c.arrow((6.2, 2.5), (7.2, 2.5), color="muted", both=True)
