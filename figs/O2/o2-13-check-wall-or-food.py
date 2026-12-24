"""O2, Chapter 13, fig:sug-check-wall. Two units each of cellulose, of chitin and of starch, without names."""

from _o2_13 import page, pair, panel, say, tag

from chb.figlib import FULL, figure

H = 2.7


def ends(c, a, b, up):
    """The bonds that go on to the next units, cut by a wavy line."""
    for p, way, d in ((a[4], -1, -1), (b[1], 1, up)):
        c.segment(p, p + (way * 0.38, d * 0.36), color="ink", width=1.0, dash="dotted")


@figure("o2-13-check-wall-or-food", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three pieces of chains, A, B and C, each with two rings. In A and in B the oxygen atom between the rings is above, and every second ring is turned over. In B carbon 2 has a group NHCOCH3 in place of OH. In C the oxygen atom is below, and both rings stand the same way up.")
def check(c):
    page(c, FULL, H)
    for x, y, x0, y0, x1, y1, kind, letter in ((1.95, 5.2, 0.08, 3.6, 6.65, 6.78, "cellobiose", "A"), (8.55, 5.2, 6.81, 3.6, 13.38, 6.78, "chitin", "B"), (5.28, 1.85, 3.43, 0.1, 10.0, 3.42, "maltose", "C")):
        panel(c, x0, y0, x1, y1)
        tag(c, letter, x0 + 0.28, y1 - 0.32)
        a, b, o = pair(c, x, y, kind, 0.82, 1.25, mark=False, left={"leave": [(4, "down")]}, right={"leave": [(1, "down" if kind == "maltose" else "up")]})
        ends(c, a, b, -1)
