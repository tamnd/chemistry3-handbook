"""P7, Chapter 11, fig:imp-minus-on-the-axis. What the direction of a point says."""

from _p7 import page
from _p7_11 import CURRENT, STRUT, VOLTAGE, say, swing

from chb.figlib import FULL, figure


def pair(c, x, y, ahead):
    """A little picture of the voltage (solid) and the current (broken)."""
    c.segment((x, y), (x + 2.1, y), color="light", width=0.6)
    swing(c, x, x + 2.1, y, 0.42, start=-0.25, turns=1.4, color=VOLTAGE, width=1.3)
    swing(c, x, x + 2.1, y, 0.3, ahead=ahead, start=-0.25, turns=1.4, color=CURRENT, dash="dashed", width=1.0)


@figure("p7-11-minus-on-the-axis", size=(FULL, 2.75), kind="map",
        alt="An axis Z' to the right and an axis -Z'' upward cross at a corner. Three arrows: to the right, the current is in step, a resistor. Upward, the current is ahead by a quarter of a swing, a layer. "
            "Downward, the current is behind by a quarter, a coil of wire. Beside each arrow the two waves are drawn.")
def axes(c):
    page(c, FULL, 2.75)
    x, y = 2.6, 3.35
    c.arrow((x, 0.5), (x, 6.45), width=0.8)
    c.arrow((x - 0.3, y), (x + 5.7, y), width=0.8)
    say(c, (x, 6.4), r"$-Z''$", pos="left", gap=4)
    say(c, (x + 5.7, y), r"$Z'$", pos="below", gap=4)
    c.arrow((x, y), (x, y + 2.3), color="accent", width=2.2)
    c.arrow((x, y), (x + 2.9, y), color="accent", width=2.2)
    c.arrow((x, y), (x, y - 2.0), color="accent", width=2.2)
    pair(c, 3.2, 5.75, 0.25)
    say(c, (5.6, 6.0), "current ahead by a quarter:")
    say(c, (5.6, 5.55), "a charged layer")
    pair(c, 8.6, y, 0.0)
    say(c, (10.9, y + 0.22), "in step:")
    say(c, (10.9, y - 0.23), "a resistor")
    pair(c, 3.2, 1.35, -0.25)
    say(c, (5.6, 1.6), "current behind by a quarter:")
    say(c, (5.6, 1.15), "a coil of wire")
    c.text((1.15, y + 1.2), STRUT + "voltage: solid", color=VOLTAGE)
    c.text((1.15, y - 1.1), STRUT + "current: broken")
