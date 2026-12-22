"""A scratched coat on iron under a drop of water: the shared drawing of the figures with zinc and with tin."""

from _p2_12 import E0, ELECTRON, IRON, WATER, crumbs, electron, plate

from chb.figlib import BACK, tint
from chb.figlib import elements as el

GAP = 1.0                                                                    # half the width of the scratch
THICK = 0.55


def scratched(c, metal, colour, x=0.0):
    """The drop on the scratch. The metal with the lower potential gives; the other one only passes electrons on."""
    first = min((metal, "Fe"), key=E0.get)
    c.path([(x - 3.3 + 6.6 * i / 60, 2.15 * (1 - (i / 30 - 1) ** 2) ** 0.6) for i in range(61)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=BACK)
    c.path([(x - 3.3 + 6.6 * i / 60, 2.15 * (1 - (i / 30 - 1) ** 2) ** 0.6) for i in range(61)], color=WATER, width=1.2)
    plate(c, x - 3.8, -2.0, x + 3.8, -THICK, IRON, 0.5, width=0.8)
    eaten = 0.45 if first != "Fe" else 0.0
    c.path([(x - GAP - eaten, 0), (x + GAP + eaten, 0), (x + GAP, -THICK), (x - GAP, -THICK)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=BACK)
    for s in (-1, 1):
        c.path([(x + s * 3.8, 0), (x + s * (GAP + eaten), 0), (x + s * GAP, -THICK), (x + s * 3.8, -THICK)], closed=True,
               width=0.7, fill=tint(colour, 0.25))
    if first == "Fe":
        n = 24
        pit = [(x - GAP + 2 * GAP * i / n, -THICK - 0.7 * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]
        c.path(pit, closed=True, color=tint(WATER, 0.72), fill=tint(WATER, 0.72), width=0.8)
        c.path(pit, width=0.8)
        el.atom(c, (x, 0.05), "Fe", r=0.36, charge=2)
        c.arrow((x, -0.95), (x, -0.4), color="muted", width=1.0)
        for s in (-1, 1):
            c.arrow((x + 0.75 * s, -1.6), (x + 2.3 * s, -0.95), color=ELECTRON, width=1.0)
            electron(c, (x + 1.45 * s, -1.31), 0.15)
            crumbs(c, x + 1.55 * s - 0.4, x + 1.55 * s + 0.4, 0, 0.35, n=40, seed=6 + s)
    else:
        for s in (-1, 1):
            el.atom(c, (x + 1.75 * s, 0.6), metal, r=0.36, charge=2)
            c.arrow((x + 2.3 * s, -0.95), (x + 0.75 * s, -1.25), color=ELECTRON, width=1.0)
            electron(c, (x + 1.55 * s, -1.1), 0.15)
    for d in (-0.2, 0.2):
        el.atom(c, (x + 0.05 + d if first != "Fe" else x + 2.35 + d, 1.35 if first != "Fe" else 0.95), "O", r=0.23)
    if first != "Fe":
        c.arrow((x + 0.05, 1.05), (x + 0.05, -THICK + 0.05), color="muted", width=1.0)
    else:
        c.arrow((x + 2.45, 0.68), (x + 2.55, 0.05), color="muted", width=1.0)
    return first
