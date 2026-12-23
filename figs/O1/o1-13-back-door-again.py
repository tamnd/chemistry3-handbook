"""O1, Chapter 13, fig:oxy-back-door. An epoxide on a ring of six opens with water, on the page and seen from the side."""

from _o1_13 import IN, OUT, bent, page, shape, way, words

from chb.figlib import FULL, figure

H = 3.1
RED = "#C8102E"


def slab(c, x, y):
    """A ring of six seen from the side, as a flat ring with its near bonds thick. Gives its six corners."""
    p = [(x - 1.45, y), (x - 0.6, y + 0.42), (x + 0.75, y + 0.42), (x + 1.45, y), (x + 0.6, y - 0.42), (x - 0.75, y - 0.42)]
    for k in range(6):
        near = k in (3, 4, 5)
        c.segment(p[k], p[(k + 1) % 6], color="ink", width=2.2 if near else 0.9)
    return p


@figure("o1-13-back-door-again", size=(FULL, H), aspect="auto", kind="structure",
        alt="Top: 1,2-epoxycyclohexane and water give trans-cyclohexane-1,2-diol. Bottom: the same seen from the side. The oxygen atom of the epoxide lies on top of the ring, water "
            "comes from below, and in the product one OH points up and the other one points down.")
def back_door(c):
    page(c, FULL, H)
    shape(c, "1-2-epoxycyclohexane", 2.6, 6.2)
    way(c, 5.4, 6.2, 1.5, above="$\\mathrm{H_2O}$, acid")
    shape(c, "trans-cyclohexane-1-2-diol", 9.8, 6.2)
    p = slab(c, 2.6, 2.5)
    a, b = p[5], p[4]
    o = ((a[0] + b[0]) / 2, a[1] + 1.35)
    for q in (a, b):
        c.segment(q, (o[0] + 0.16 * (1 if q[0] > o[0] else -1), o[1] - 0.2), color=RED, width=1.3)
    c.text(o, "$\\mathrm{O}$", color=RED)
    words(c, o[0] + 0.3, o[1] + 0.1, "with a proton", "mutedtext", "right")
    w = (b[0] + 0.75, 0.75)
    c.text(w, "$\\mathrm{H_2O}$", color=IN)
    bent(c, (w[0] - 0.38, w[1] + 0.1), (b[0] + 0.02, b[1] - 0.12), -0.22, IN)
    words(c, w[0] + 0.45, w[1], "from below", "mutedtext", "right")
    way(c, 5.4, 2.5, 1.5)
    q = slab(c, 9.8, 2.5)
    a, b = q[5], q[4]
    c.segment(a, (a[0], a[1] + 1.05), color=RED, width=1.3)
    c.text((a[0], a[1] + 1.3), "$\\mathrm{OH}$", color=RED)
    c.segment(b, (b[0], b[1] - 0.85), color=IN, width=1.3)
    c.text((b[0], b[1] - 1.1), "$\\mathrm{OH}$", color=IN)
    words(c, 8.6, 3.85, "the old one", RED, "left")
    words(c, 10.85, 1.0, "the new one", IN, "right")
    assert OUT
