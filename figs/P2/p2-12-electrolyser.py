"""P2, Chapter 12, fig:cor-electrolyser. Water between two metals and a skin that lets only hydrogen ions pass."""

from _p2_12 import WATER
from _p2_12_push import ELECTRON, electron, source

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

COLOURS = "real"


def molecule(c, x, y, kind):
    if kind == "H2":
        for d in (-0.13, 0.13):
            el.atom(c, (x + d, y), "H", r=0.17, show="none")
    elif kind == "O2":
        for d in (-0.17, 0.17):
            el.atom(c, (x + d, y), "O", r=0.22, show="none")
    else:
        for d in (-0.2, 0.2):
            el.atom(c, (x + d, y - 0.15), "H", r=0.14, show="none")
        el.atom(c, (x, y), "O", r=0.22, show="none")


@figure("p2-12-electrolyser", size=(WIDE, 3.1), kind="apparatus",
        alt="A thin membrane stands between two porous plates. Water comes in at the left, oxygen leaves at the left. "
            "Hydrogen ions go through the membrane to the right, where hydrogen leaves. Electrons go through the wire and "
            "the source from the left plate to the right plate.")
def stack(c):
    for x0, x1, col, k in ((0, 2.0, WATER, 0.72), (5.0, 7.0, "#DDE3EA", 0.5)):
        c.path([(x0, 0), (x1, 0), (x1, 3.6), (x0, 3.6)], closed=True, color=None, fill=tint(col, k), layer=BACK)
    for x0, x1 in ((2.0, 2.6), (4.4, 5.0)):
        c.path([(x0, 0), (x1, 0), (x1, 3.6), (x0, 3.6)], closed=True, width=0.7, fill="#B9BDC2", layer=BACK)
        for i in range(12):
            c.circle((x0 + 0.15 + 0.3 * (i % 2), 0.2 + 0.29 * i), 0.06, n=10, width=0.3, fill="white")
    c.path([(2.6, 0), (4.4, 0), (4.4, 3.6), (2.6, 3.6)], closed=True, width=0.7, fill=tint("#D9A441", 0.72), layer=BACK)
    c.path([(0, 0), (7.0, 0), (7.0, 3.6), (0, 3.6)], closed=True, width=1.1)
    for y in (0.7, 1.75, 2.8):
        el.atom(c, (3.05, y), "H", r=0.28, charge=1)
        c.arrow((3.45, y), (4.15, y), width=0.9)
    molecule(c, 1.0, 0.8, "H2O")
    molecule(c, 0.55, 1.6, "H2O")
    molecule(c, 1.35, 2.5, "O2")
    molecule(c, 5.6, 0.9, "H2")
    molecule(c, 6.3, 1.7, "H2")
    molecule(c, 5.7, 2.5, "H2")
    c.arrow((-0.8, 0.8), (0.0, 0.8), width=1.0)
    c.text((-0.9, 0.8), "water", pos="left", gap=0)
    c.arrow((0.0, 2.9), (-0.8, 2.9), width=1.0)
    c.text((-0.9, 2.9), "oxygen", pos="left", gap=0)
    c.arrow((7.0, 2.9), (7.8, 2.9), width=1.0)
    c.text((7.9, 2.9), "hydrogen", pos="right", gap=0)
    ph.wire(c, [(2.3, 3.6), (2.3, 4.6), (3.05, 4.6)])
    ph.wire(c, [(3.95, 4.6), (4.7, 4.6), (4.7, 3.6)])
    source(c, 3.5, 4.6, 0.45, flip=True)
    electron(c, (2.3, 4.2), 0.15)
    c.arrow((1.95, 3.85), (1.95, 4.5), color=ELECTRON, width=1.0)
    electron(c, (4.7, 4.2), 0.15)
    c.arrow((5.05, 4.5), (5.05, 3.85), color=ELECTRON, width=1.0)
    c.text((1.7, 4.2), "anode", pos="left", gap=0)
    c.text((5.3, 4.2), "cathode", pos="right", gap=0)
    c.text((3.5, -0.35), "membrane")
