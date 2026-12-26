"""P5, Chapter 6, fig:nmd-three-views. Two bonds on one atom, two weights on two springs, two levels that push."""

from _p5 import GREY, SHAKE, page
from _p5_06 import ball, bent, spring

from chb.figlib import figure


@figure("p5-06-no-bond-of-its-own", size=(5.3, 2.2), kind="drawing",
        alt="Three pictures side by side. Left, a molecule of water with a question mark at each of its two equal bonds. Middle, two equal balls hang on two equal springs, and a thin spring joins them. "
            "Right, two equal levels in the middle become two levels, one higher and one lower.")
def three(c):
    page(c, 5.3, 2.2)
    for x in (4.45, 9.0):
        c.segment((x, 0.3), (x, 5.3), color="light", width=0.7)
    for x, words in ((2.2, "two bonds, one atom"), (6.72, "two weights, one thin spring"), (11.25, "two levels, one push")):
        c.text((x, 0.35), r"\strut " + words, size="small")
    spots = bent(c, 2.2, 3.7, size=1.6)
    for (x, y), s in zip(spots[1:], (-1, 1), strict=True):
        c.text(((x + spots[0][0]) / 2 + 0.42 * s, (y + spots[0][1]) / 2 + 0.3), "?", color=SHAKE)
    c.text((2.2, 1.55), r"\strut they are equal", size="small", color="mutedtext")
    c.segment((5.2, 5.0), (8.25, 5.0), width=1.6)
    for x in (5.9, 7.55):
        spring(c, (x, 5.0), (x, 2.75), turns=8, height=0.14)
        ball(c, x, 2.5, 0.28)
    spring(c, (6.18, 2.5), (7.27, 2.5), turns=6, height=0.07, width=0.6, lead=0.05)
    c.arrow((5.9, 2.05), (5.9, 1.3), color=SHAKE, width=1.4, both=True)
    c.text((7.55, 1.65), r"\strut soon, too", size="small", color="mutedtext")
    y = 3.05
    c.segment((9.5, y + 0.03), (10.5, y + 0.03), width=1.4)
    c.segment((9.5, y - 0.06), (10.5, y - 0.06), width=1.4)
    for s in (-1, 1):
        c.segment((11.6, y + 1.1 * s), (12.9, y + 1.1 * s), width=1.4, color=SHAKE)
        c.segment((10.5, y), (11.6, y + 1.1 * s), color=GREY, width=0.8, dash="dashed")
    c.text((12.25, y + 1.1), r"\strut 3756", pos="above", size="small", gap=1)
    c.text((12.25, y - 1.1), r"\strut 3657", pos="below", size="small", gap=1)
    c.text((10.0, y), r"\strut equal", pos="above", size="small", gap=4)
