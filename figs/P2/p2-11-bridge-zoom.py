"""P2, Chapter 11, fig:ele-bridge-zoom. In the bridge only ions move, and they keep both beakers neutral."""

from _p2_11 import BLUE

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import elements as el

IONS = (("K", 0.95, 1.75), ("S", 2.05, 0.75), ("K", 3.1, 1.45), ("K", 4.1, 0.55), ("S", 5.1, 1.7), ("K", 6.1, 0.8),
        ("K", 6.9, 1.8), ("S", 7.75, 0.7), ("K", 8.75, 1.4))


@figure("p2-11-bridge-zoom", size=(FULL, 2.2), kind="particles",
        alt="A piece of the salt bridge between two liquids. Inside are six potassium ions with one plus and three "
            "sulfate ions with two minus. Arrows on the potassium ions point right, to the copper side. Arrows on the "
            "sulfate ions point left, to the zinc side. There is no electron.")
def bridge_zoom(c):
    assert sum(1 if s == "K" else -2 for s, _, _ in IONS) == 0
    c.path([(0, 0), (9.6, 0), (9.6, 2.4), (0, 2.4)], closed=True, color=None, fill=tint("muted", 0.88), layer=BACK)
    c.path([(-1.5, 0), (0, 0), (0, 2.4), (-1.5, 2.4)], closed=True, color=None, fill=tint("muted", 0.96), layer=BACK)
    c.path([(9.6, 0), (11.1, 0), (11.1, 2.4), (9.6, 2.4)], closed=True, color=None, fill=tint(BLUE, 0.75), layer=BACK)
    for y in (0, 2.4):
        c.segment((-1.5, y), (11.1, y), width=1.0)
    for s, x, y in IONS:
        if s == "K":
            el.atom(c, (x, y), "K", r=0.27, charge=1)
            c.arrow((x + 0.32, y), (x + 0.78, y), width=0.9)
        else:
            ch.molecule(c, (x, y), "SO4^2-", r=0.14)
            c.label((x + 0.34, y + 0.34), "2-", pos="center")
            c.arrow((x - 0.4, y), (x - 0.86, y), width=0.9)
    c.text((-0.75, 2.75), "zinc side")
    c.text((10.35, 2.75), "copper side")
    c.text((4.8, 2.75), "salt bridge")
    c.label((-0.75, 1.75), "\\mathrm{Zn^{2+}}", pos="center")
    c.text((-0.75, 1.2), "comes in")
    c.label((10.35, 1.75), "\\mathrm{Cu^{2+}}", pos="center")
    c.text((10.35, 1.2), "goes out")
    c.text((4.8, -0.4), "not to scale, and the water is not drawn", color="muted")
