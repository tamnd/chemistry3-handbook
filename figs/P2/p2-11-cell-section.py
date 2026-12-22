"""P2, Chapter 11, fig:ele-cell-section. The cell of zinc and copper with everything that moves in it."""

from _p2_11 import BLUE, COPPER, ELECTRON, ZINC, electron
from _p2_11_cell import LEFT, RIGHT, TOP, WIDE_B, beakers, bridge, metals

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import physics as pl


@figure("p2-11-cell-section", size=(FULL, 3.6), kind="apparatus",
        alt="Two beakers. In the left one a zinc strip stands in a clear liquid and a zinc ion leaves it. In the right "
            "one a copper strip stands in a blue liquid and a copper ion comes to it. A wire with a lamp joins the "
            "strips, and electrons move in it from zinc to copper; the current arrow points the other way. A bent tube "
            "with salt water joins the liquids: potassium ions move in it to the right and sulfate ions to the left.")
def cell(c):
    beakers(c, ("muted", BLUE))
    _, _, _, y1, w = bridge(c)
    a, b = metals(c, (ZINC, COPPER))
    lamp = (LEFT + RIGHT + WIDE_B) / 2
    pl.wire(c, [(a, 3.6), (a, TOP), (lamp - 0.35, TOP)])
    pl.wire(c, [(lamp + 0.35, TOP), (b, TOP), (b, 3.6)])
    pl.lamp(c, (lamp - 0.35, TOP), (lamp + 0.35, TOP), r=0.35)
    for x in (1.5, 2.3, 3.1, 5.9, 6.7, 7.5):
        electron(c, (x, TOP), 0.15)
    c.arrow((1.7, TOP + 0.42), (2.9, TOP + 0.42), color=ELECTRON, width=1.0)
    c.text((2.3, TOP + 0.75), "electrons", color=ELECTRON)
    c.arrow((7.3, TOP + 0.42), (6.1, TOP + 0.42), width=1.0)
    c.label((6.7, TOP + 0.75), "I", pos="center")
    c.text((a - 0.42, 4.0), "$-$")
    c.text((b + 0.42, 4.0), "$+$")
    # the ions at the metals
    el.atom(c, (LEFT + 1.85, 0.75), "Zn", r=0.36, charge=2)
    c.arrow((LEFT + 1.08, 0.75), (LEFT + 1.44, 0.75), width=0.9)
    el.atom(c, (RIGHT + 1.55, 0.75), "Cu", r=0.36, charge=2)
    c.arrow((RIGHT + 1.96, 0.75), (RIGHT + 2.32, 0.75), width=0.9)
    # the ions in the bridge
    m = y1 - w / 2
    el.atom(c, (3.75, m), "K", r=0.25, charge=1)
    c.arrow((4.05, m), (4.5, m), width=0.8)
    ch.molecule(c, (5.45, m), "SO4^2-", r=0.12)
    c.arrow((5.12, m), (4.67, m), width=0.8)
    c.text((LEFT + WIDE_B / 2, -0.4), "zinc sulfate in water")
    c.text((RIGHT + WIDE_B / 2, -0.4), "copper sulfate in water")
    c.text((LEFT - 0.25, 1.9), "zinc", pos="left", gap=0)
    c.text((RIGHT + WIDE_B + 0.25, 1.9), "copper", pos="right", gap=0)
    c.text((lamp, y1 - w - 0.35), "salt bridge")
    ch.not_to_scale(c, (lamp, -0.4), water=False)
