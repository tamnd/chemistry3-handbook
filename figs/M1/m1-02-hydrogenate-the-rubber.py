"""M1, Chapter 2, fig:gnt-hydrogen. One unit of rubber with its double bond, and the same unit with two hydrogen atoms more."""

from _m1_02 import CHAIN, END, FULL, GREY, INK, RIGHT, SMALL, bold, figure, page, say, tint

R = 0.95


def piece(c, x, y, full):
    """The unit from left to right, with the two carbon atoms of the double bond at (x, y) and (x + R, y)."""
    a, b = (x, y), (x + R, y)
    left, right = (x - 0.5 * R, y - 0.87 * R), (x + 1.5 * R, y - 0.87 * R)
    if not full:
        c.polygon([(x - 0.12, y - 0.17), (x + R + 0.12, y - 0.17), (x + R + 0.12, y + 0.17), (x - 0.12, y + 0.17)], color=None, fill=tint(SMALL, 0.7), width=0)
        c.segment((x, y - 0.06), (x + R, y - 0.06), color=INK, width=1.4)
        c.segment((x, y + 0.06), (x + R, y + 0.06), color=INK, width=1.4)
    else:
        c.segment(a, b, color=INK, width=1.4)
        for p in (a, b):
            c.segment(p, (p[0] + 0.24 * R, p[1] + 0.68 * R), color=RIGHT, width=1.4)
            say(c, p[0] + 0.3 * R, p[1] + 0.9 * R, bold("H"), color=RIGHT, size="small")
    c.path([a, (x - 0.5 * R, y + 0.87 * R)], color=INK, width=1.4)
    c.path([a, left, (x - 1.5 * R, y - 0.87 * R)], color=INK, width=1.4)
    c.path([b, right, (x + 2.5 * R, y - 0.87 * R)], color=INK, width=1.4)
    for q, s in (((x - 1.5 * R, y - 0.87 * R), -1), ((x + 2.5 * R, y - 0.87 * R), 1)):
        c.segment((q[0], q[1] - 0.22), (q[0], q[1] + 0.22), color=CHAIN, width=1.8)
        say(c, q[0] + 0.18 * s, q[1] - 0.5, ["to the next", "piece"], pos="right" if s < 0 else "left", color=CHAIN)


@figure("m1-02-hydrogenate-the-rubber", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="Two skeletal formulas. Left: a unit of rubber, a chain of four carbon atoms with a double bond in the middle and a methyl group. Right: the same unit with a single bond, and two new hydrogen atoms in green. The two bonds to the next "
            "pieces are the same in both.")
def hydrogen(c):
    page(c, FULL, 1.85)
    say(c, 2.75, 4.35, bold("before"))
    say(c, 10.1, 4.35, bold("after"))
    piece(c, 2.3, 2.6, False)
    piece(c, 9.65, 2.6, True)
    c.arrow((5.4, 2.6), (7.6, 2.6), color=GREY, width=1.4)
    say(c, 6.5, 2.95, "$+\\;\\mathrm{H}_2$", color=RIGHT, size="small")
    assert END
