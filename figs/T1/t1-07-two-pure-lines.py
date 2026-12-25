"""T1, Chapter 7, Section 1. The vapour pressures of propane, isobutane and butane against the temperature."""

from _t1 import page, words
from _t1_07 import BUT, GREY, ISO, P_BUTANE, P_ISO, P_PROPANE, PROP, SEA, TT, plot

from chb.figlib import FULL, figure

H = 3.2


@figure("t1-07-two-pure-lines", size=(FULL, H), kind="graph",
        alt="Vapour pressure in bar against the temperature from minus 30 to 40 degrees Celsius. Three curves climb to the right. Propane is the highest: 1.7 bar at minus 30, 4.7 at 0 and 13.7 at 40. Isobutane: 1.6 at 0 and 5.3 at 40. Butane is the lowest: 1.0 at 0 and 3.8 at 40. A dashed line stands at 1.01 bar, the air at the sea. Butane drops below it at minus 0.5 degrees and isobutane at minus 12.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.35, 11.3, 7.2), (-30, 40), (0, 14), (-30, -20, -10, 0, 10, 20, 30, 40), (0, 2, 4, 6, 8, 10, 12, 14), "Temperature, °C", "Vapour pressure, bar", grid=True,
              tick=lambda v: f"{v}".replace("-", "−"))
    for table, colour, name, dy in ((P_PROPANE, PROP, "propane", 0), (P_ISO, ISO, "isobutane", 0.12), (P_BUTANE, BUT, "butane", -0.12)):
        c.path([at(t, p) for t, p in zip(TT, table) if t >= -30], color=colour, width=2.0)
        x, y = at(40, table[-1])
        words(c, x + 0.15, y + dy, name, pos="right", colour=colour)
    c.segment(at(-30, SEA), at(40, SEA), color=GREY, width=1.1, dash="dashed")
    words(c, at(40, 0)[0] + 0.15, at(0, SEA)[1], ["air at the sea"], pos="right", colour=GREY)
