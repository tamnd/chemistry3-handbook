"""An electron in the empty place of a chloride ion, and the box of which it is the only tenant."""

from _m2_vac import *

S = 1.0


def cloud(c, x, y, r):
    """A ball that is dense in the middle and fades to its edge."""
    for k in range(9):
        c.circle((x, y), r * (1 - k / 9), fill=tint("#7C3AED", 0.93 - 0.085 * k), color=tint("#7C3AED", 0.93 - 0.085 * k), width=0.2)


@figure("m2-09-electron-in-an-empty-room", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Left: a layer of salt with an empty chloride place in the middle. An electron cloud fills the place, dense in the middle and thin at the edge. Four sodium ions stand around it in the layer, and one more is above and one below the page. Right: a box with two levels. The electron is on the lower one, and an arrow to the upper one says that blue light is taken, 2.75 electronvolt.")
def room(c):
    page(c, FULL, 2.6)
    at = layer(c, 1.25, 1.1, 5, 5, S, faults={(2, 1): None}, swap=False)
    x, y = at(2, 1)
    cloud(c, x, y, 0.62 * S)
    for i, j in ((1, 1), (3, 1), (2, 0), (2, 2)):
        ion(c, *at(i, j), "Na+", S)
    words(c, 3.25, 0.3, "one Na⁺ more above, one below", colour="mutedtext")
    lo, hi = 1.65, 4.75
    c.segment((8.3, 0.95), (8.3, 5.9), color="ink", width=2.2)
    c.segment((11.2, 0.95), (11.2, 5.9), color="ink", width=2.2)
    c.segment((8.3, 0.95), (11.2, 0.95), color="ink", width=2.2)
    for v, f in ((lo, 1), (hi, 2)):
        c.segment((8.3, v), (11.2, v), color=INK2, width=1.1)
        c.path([(8.3 + 2.9 * k / 60, v + 0.5 * math.sin(f * math.pi * k / 60)) for k in range(61)], color="#7C3AED", width=1.8)
    c.arrow((9.75, lo + 0.62), (9.75, hi - 0.1), color=BLUE, width=2.6)
    lines(c, 11.45, 3.55, ("takes 2.75 eV,", "blue light"), "right", BLUE)
    words(c, 11.45, lo, "lowest level", "right", "mutedtext")
    words(c, 11.45, hi, "next level", "right", "mutedtext")
    note(c, 13.45, 0.3, "model, not to scale")
