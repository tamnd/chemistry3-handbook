"""P2, Chapter 5, fig:far-wet-towel. The Gibbs energy of the drying of water against the humidity of the air, at 25 °C."""

import math

from _p2_05 import RT, WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


def dry(h):
    """The change of G for one mole of water that goes into air of the humidity h (1 is 100 percent), in kJ/mol."""
    return RT * math.log(h)


assert f"{dry(0.5):.1f} {dry(0.1):.1f} {dry(1):.0f}" == "-1.7 -5.7 0"


@figure("p2-05-wet-towel", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="The Gibbs energy for one mole of water that goes into the air, against the humidity from 0 to 120 percent. The curve "
            "climbs from minus 7.4 at 5 percent through minus 5.7 at 10 percent and minus 1.7 at 50 percent to zero at 100 "
            "percent, and is a little above zero at 120 percent. Below zero the towel dries, above zero dew forms.")
def wet_towel(c):
    pl.plot_frame(c, 0, 120, -8, 2, x="", y="", xticks=(0, 20, 40, 60, 80, 100, 120), yticks=(-8, -6, -4, -2, 0, 2))
    c.label((0, 2), r"\Delta G,\ \mathrm{kJ/mol}", pos="above right", gap=8)
    c.text((60, -8), "humidity of the air, percent", pos="below", gap=18)
    c.segment((0, 0), (120, 0), color="ink", width=0.9)
    c.curve([(h, dry(h / 100)) for h in (5 + 115 * i / 120 for i in range(121))], color=WATER, width=1.5)
    for h, w, pos in ((10, "a desert day: −5.7", "right"), (50, "the room: −1.7", "below right"), (100, "at rest", "below")):
        c.point((h, dry(h / 100)), r=2.6, color=WATER)
        c.text((h, dry(h / 100)), w, pos=pos, gap=5)
    c.text((106, 1.3), "dew forms", pos="center", gap=0, color="muted")
    c.text((85, -4.5), "the towel dries", pos="center", gap=0, color="muted")
