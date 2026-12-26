"""B1, Chapter 5, fig:fld-check-broke. One chain before and after three treatments: a cut, an unfolding, a bridge turned into two SH."""

from _b1 import STRUT, page
from _b1_05 import PALE, SMALL, SULFUR, ball, bead, beads, bridge, opened, places
from chb.figlib import FULL, figure


def inset(c, x, y, whole):
    """The two sulfur atoms, magnified."""
    c.circle((x, y), 0.62, n=60, fill="white", color="muted", width=0.9)
    if whole:
        bridge(c, (x - 0.28, y), (x + 0.28, y), 0.14)
        for s in (-1, 1):
            c.circle((x + 0.28 * s, y), 0.19, fill=PALE, color=SULFUR, width=1.0)
            c.label((x + 0.28 * s, y), r"\mathrm{S}", pos="center", color=SULFUR)
    else:
        c.label((x, y + 0.18), r"\mathrm{SH}", pos="center", color=SULFUR)
        c.label((x, y - 0.18), r"\mathrm{HS}", pos="center", color=SULFUR)


@figure("b1-05-check-what-broke", size=(FULL, 2.45), kind="drawing",
        alt="Four pictures of a chain of 19 beads. Before: folded, with an S-S bridge in the middle. a: the chain is cut, and a piece of three beads lies apart; the S-S bridge is whole. b: the chain "
            "is loose, all its beads are there and the S-S bridge is whole. c: the chain is folded as before, but the two sulfur beads now read SH and are not joined.")
def draw(c):
    page(c, FULL, 2.45)
    xs, y, s = (1.6, 5.1, 8.55, 11.85), 3.75, 0.5
    for x, word in zip(xs, ("before", "a", "b", "c")):
        c.text((x, 5.85), STRUT + (word if word == "before" else rf"\emph{{{word}}}"))
    c.segment((3.2, 0.4), (3.2, 5.9), color="light", width=0.9)
    ball(c, xs[0], y, s, r=0.185)
    # a: the bond between beads 15 and 16 is cut
    at = places(xs[1], y, s)
    far = at.copy()
    far[16:] += (-0.42, -0.62)
    beads(c, far[:16], SMALL[:16], r=0.185)
    beads(c, far[16:], SMALL[16:], r=0.185, bridges=())
    m = (far[15] + far[16]) / 2
    for d in (-1, 1):
        c.segment(m + (0.1 * d - 0.09, -0.16), m + (0.1 * d + 0.09, 0.16), color="#BE123C", width=1.6)
    # b: open
    beads(c, opened(xs[2], y - 0.35, 0.37, turn=0), r=0.17)
    # c: the bridge is gone, and the shape is not
    ball(c, xs[3], y, s, r=0.185)
    at = places(xs[3], y, s)
    u = at[13] - at[5]
    c.segment(at[5] + 0.18 * u, at[5] + 0.82 * u, color="#DBE8E8", width=4.0)
    for k in (5, 13):
        bead(c, "cys", *at[k], 0.185)
    for x, whole in zip(xs, (True, True, True, False)):
        inset(c, x, 1.15, whole)
        c.segment((x, 1.77), (x, 2.3), color="muted", width=0.7)
