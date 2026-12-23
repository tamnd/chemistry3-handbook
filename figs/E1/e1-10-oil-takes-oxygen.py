"""E1, Chapter 10, fig:glu-oil-takes-oxygen. Two tails of linseed oil before and after oxygen from the air."""

from _e1_10 import OXYGEN, bond2, letter, page, words, zigzag

from chb.figlib import FULL, figure


def tail(c, x, y, doubles, up=True):
    """A piece of a tail with nine carbons. doubles are the bonds, from 0, that are double. Gives its corners."""
    z = zigzag((x, y), 9, 0.62, up=up)
    c.path(z, color="ink", width=1.3)
    for k in doubles:
        bond2(c, z[k], z[k + 1], off=0.11, width=1.3)
    for e, d in ((z[0], -1), (z[-1], 1)):
        c.segment(e, (e[0] + d * 0.45, e[1]), color="muted", width=1.0, dash="dotted")
    return z


@figure("e1-10-oil-takes-oxygen", size=(FULL, 2.2), kind="structure",
        alt="Left: two tails of oil, one over the other, each a zigzag of nine corners with two double bonds, and between them a molecule of oxygen, two letters O with a double bond. Right: "
            "the same two tails, now with a letter O between them that has a bond to each of the two. The double bonds have moved by one place.")
def oxygen(c):
    page(c, FULL, 2.2)
    tail(c, 0.6, 4.15, (2, 5))
    tail(c, 0.6, 1.95, (2, 5), up=False)
    letter(c, (2.75, 3.2), r"\mathrm{O}", 0.2, OXYGEN)
    letter(c, (3.55, 3.2), r"\mathrm{O}", 0.2, OXYGEN)
    for d in (-0.06, 0.06):
        c.segment((2.98, 3.2 + d), (3.32, 3.2 + d), color=OXYGEN, width=1.3)
    words(c, 3.95, 3.2, "from the air", pos="right")
    c.arrow((6.35, 3.0), (7.45, 3.0), color="ink", width=1.6)
    a = tail(c, 8.0, 4.15, (3, 5))
    b = tail(c, 8.0, 1.95, (3, 5), up=False)
    p, q = a[2], b[2]
    m = (p[0], (p[1] + q[1]) / 2)
    c.segment(p, q, color=OXYGEN, width=1.6)
    letter(c, m, r"\mathrm{O}", 0.21, OXYGEN)
    words(c, m[0] + 0.4, m[1], "a bridge", pos="right")
    words(c, 3.0, 0.75, "two tails with weak points")
    words(c, 10.4, 0.75, "tied together, and heavier")
