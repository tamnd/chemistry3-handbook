"""P4, Chapter 4, fig:ste-ring. A ring in which each pair is balanced, and a ring in which the molecules run round."""

from _p4_04 import BACK, FORWARD, FULL, GREY, HIDDEN, np, page, stream

from chb.figlib import figure


def corners(x, y, r=1.75):
    return [(x, y + r), (x + 0.92 * r, y - 0.62 * r), (x - 0.92 * r, y - 0.62 * r)]


def nodes(c, ps):
    for p, n in zip(ps, "ABC", strict=True):
        c.circle(p, 0.36, n=48, width=1.0, color=GREY, fill="white")
        c.label(p, rf"\mathrm{{{n}}}", pos="center")


def along(p, q, side, cut=0.5):
    """The ends of an arrow from p to q, cut at the circles and moved to one side."""
    p, q = np.array(p), np.array(q)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]]) * side
    return p + cut * u + n, q - cut * u + n


@figure("p4-04-ring-that-cannot-turn", size=(FULL, 2.05), kind="mechanism",
        alt="Two triangles with A, B and C. Left, each side has two arrows of the same width in opposite directions: at rest. Right, each side has one arrow, and all three go round the same way. It is "
            "crossed out: not at equilibrium.")
def rings(c):
    page(c, FULL, 2.05)
    left, right = corners(3.2, 2.85), corners(10.2, 2.85)
    for i in range(3):
        p, q = left[i], left[(i + 1) % 3]
        stream(c, *along(p, q, 0.14), 0.12, FORWARD)
        stream(c, *along(q, p, 0.14), 0.12, BACK)
        stream(c, *along(right[i], right[(i + 1) % 3], 0), 0.16, HIDDEN)
    nodes(c, left)
    nodes(c, right)
    c.text((3.2, 0.95), "each pair balanced by itself", pos="center", color=FORWARD)
    c.text((3.2, 0.45), "this is rest", pos="center", color="muted")
    c.text((10.2, 0.95), "amounts constant, and it turns", pos="center", color=HIDDEN)
    c.text((10.2, 0.45), "not at equilibrium", pos="center", color=BACK)
    c.segment((9.8, 2.35), (10.6, 3.15), color=BACK, width=2.2)
    c.segment((9.8, 3.15), (10.6, 2.35), color=BACK, width=2.2)
