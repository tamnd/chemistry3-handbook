"""B3, Chapter 10, fig:swi-the-other-sugar. Milk sugar, galactose joined to carbon 4 of glucose, and allolactose, joined to carbon 6. Rings with the groups above and below them; in milk sugar the ring of glucose is turned over."""

from _b3 import page
from _b3_01 import words
from chb.figlib import FULL, figure

RED = "#BE123C"
RING = {"O": (0.5, 0.56), 1: (1.0, 0.0), 2: (0.5, -0.56), 3: (-0.5, -0.56), 4: (-1.0, 0.0), 5: (-0.5, 0.56)}
GALACTOSE = {1: "u", 2: "d", 3: "u", 4: "u"}                              # where the oxygen atom of each carbon stands: up or down
GLUCOSE = {1: "u", 2: "d", 3: "u", 4: "d"}


def sugar(c, x, y, groups, s=1.0, over=False, leave=()):
    """A ring with its middle at (x, y). over turns it about the level line, and then the edge from carbon 5 to the oxygen is the near one. Gives the places of its atoms."""
    f = -1 if over else 1
    at = {k: (x + s * u, y + s * f * v) for k, (u, v) in RING.items()}
    for a, b in ((1, 2), (2, 3), (3, 4), (4, 5)):
        c.segment(at[a], at[b], width=2.0 if (a, b) == (2, 3) and not over else 1.0)
    q = at["O"]
    for a in (5, 1):
        p = at[a]
        c.segment(p, (p[0] + 0.76 * (q[0] - p[0]), p[1] + 0.76 * (q[1] - p[1])), width=2.0 if over and a == 5 else 1.0)
    c.text(q, r"$\mathrm{O}$", color="#B91C1C")
    for k, way in groups.items():
        if k in leave:
            continue
        d = f * (1 if way == "u" else -1)
        p = at[k]
        far = 0.35 * s if k == 1 else 0                      # clear of the ring atom beside it
        c.segment(p, (p[0], p[1] + d * (0.4 * s + far)), width=1.0)
        c.text((p[0], p[1] + d * (0.6 * s + far)), r"$\mathrm{OH}$" if k != 4 else r"$\mathrm{HO}$", color="#B91C1C")
    if 5 not in leave:
        p = at[5]
        c.segment(p, (p[0], p[1] + 0.42 * s * f), width=1.0)
        c.text((p[0], p[1] + 0.64 * s * f), r"$\mathrm{CH_2OH}$")
    return at


@figure("b3-10-sugar-that-is-not-the-sugar", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Two molecules, each with a ring of galactose on the left and a ring of glucose on the right. In milk sugar an oxygen atom joins carbon 1 of galactose to carbon 4 of glucose. In allolactose it joins it to carbon 6 of glucose, outside the ring.")
def other_sugar(c):
    page(c, FULL, 2.3)
    s = 0.86
    a = sugar(c, 1.6, 3.1, GALACTOSE, s, leave=(1,))
    b = sugar(c, 4.75, 3.1, GLUCOSE, s, over=True, leave=(4,))
    m = ((a[1][0] + b[4][0]) / 2, 3.65)
    for p in (a[1], b[4]):
        c.segment(p, (p[0] + 0.76 * (m[0] - p[0]), p[1] + 0.76 * (m[1] - p[1])), color=RED, width=1.6)
    c.text(m, r"$\mathrm{O}$", color="#B91C1C")
    c.text((b[4][0] - 0.05, b[4][1] - 0.28), "4", color=RED)
    words(c, 3.1, 0.55, "milk sugar")
    a = sugar(c, 8.2, 3.4, GALACTOSE, s, leave=(1,))
    o = (a[1][0], a[1][1] + 0.55)
    six = (o[0] + 0.85, o[1])
    five = (six[0], six[1] - 0.72)
    sugar(c, five[0] + 0.5 * s, five[1] - 0.56 * s, GLUCOSE, s, leave=(5,))
    c.segment(a[1], (o[0], o[1] - 0.17), color=RED, width=1.6)
    c.segment((o[0] + 0.17, o[1]), six, color=RED, width=1.6)
    c.segment(six, five, color=RED, width=1.6)
    c.text(o, r"$\mathrm{O}$", color="#B91C1C")
    c.text((six[0] + 0.12, six[1] + 0.2), "6", color=RED)
    words(c, 9.9, 0.55, "allolactose")
    words(c, 1.6, 5.25, "galactose", colour="mutedtext")
    words(c, 4.75, 5.25, "glucose", colour="mutedtext")
    words(c, 8.2, 5.25, "galactose", colour="mutedtext")
    words(c, 10.9, 5.25, "glucose", colour="mutedtext")
