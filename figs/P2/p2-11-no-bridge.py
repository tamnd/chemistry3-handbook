"""P2, Chapter 11, fig:ele-no-bridge. Without the bridge each beaker gets a charge, and the current stops at once."""

from _p2_11 import BLUE, COPPER, ZINC, electron
from _p2_11_cell import LEFT, RIGHT, TOP, WIDE_B, beakers, metals

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("p2-11-no-bridge", size=(FULL, 2.7), kind="apparatus",
        alt="Left: the two beakers joined by the wire and the lamp only. The liquid at the zinc has a plus charge too "
            "much and the liquid at the copper a minus charge too much. The lamp is dark. Right: a graph of the current "
            "against time. It is 10 milliamperes, falls to zero at the moment when the bridge goes out, and comes back "
            "when the bridge is in again.")
def no_bridge(c):
    beakers(c, ("muted", BLUE))
    a, b = metals(c, (ZINC, COPPER))
    lamp = (LEFT + RIGHT + WIDE_B) / 2
    pl.wire(c, [(a, 3.6), (a, TOP), (lamp - 0.35, TOP)])
    pl.wire(c, [(lamp + 0.35, TOP), (b, TOP), (b, 3.6)])
    pl.lamp(c, (lamp - 0.35, TOP), (lamp + 0.35, TOP), r=0.35)
    for x in (2.0, 3.0, 6.0, 7.0):
        electron(c, (x, TOP), 0.15)
    for y in (0.6, 1.25, 1.9):
        c.text((LEFT + 2.1, y), "$+$")
        c.text((RIGHT + 1.3, y), "$-$")
    c.text((LEFT + WIDE_B / 2, -0.4), "too much plus")
    c.text((RIGHT + WIDE_B / 2, -0.4), "too much minus")
    c.text((lamp, 1.3), "no bridge")
    c.text((lamp, TOP + 0.65), "dark, and no current")
    # the current against time: simulated steps, the falls take less than a millionth of a second
    x0, y0, w, h = 11.0, 0.3, 4.6, 3.1
    c.arrow((x0, y0), (x0 + w + 0.4, y0), width=0.9)
    c.arrow((x0, y0), (x0, y0 + h + 0.6), width=0.9)
    pts = [(0, 1), (1.5, 1), (1.5, 0), (3.1, 0), (3.1, 1), (4.6, 1)]
    c.path([(x0 + p, y0 + 2.4 * q) for p, q in pts], width=1.8)
    c.text((x0 + w + 0.4, y0 - 0.4), "time", pos="left", gap=0)
    c.text((x0 - 0.1, y0 + h + 0.9), "current", pos="right", gap=0)
    for v, words in ((2.4, "10 mA"), (0, "0")):
        c.segment((x0 - 0.1, y0 + v), (x0, y0 + v), width=0.9)
        c.text((x0 - 0.2, y0 + v), words, pos="left", gap=0)
    c.text((x0 + 2.3, y0 + 1.6), "bridge")
    c.text((x0 + 2.3, y0 + 1.15), "out")
