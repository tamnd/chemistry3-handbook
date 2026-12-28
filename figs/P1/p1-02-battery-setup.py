"""P1, Chapter 2, fig:mol-battery-setup. A battery, five resistors side by side with a meter
across them, two pencils in water, and a tube that catches the hydrogen. 60 mA through 20 ohm is 1.20 V."""

import math

from _p1_02 import EURO1, MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

GROUP = 100 / 5                               # ohm, five resistors of 100 ohm side by side
assert abs(0.060 * GROUP - 1.20) < 1e-9 and abs(0.100 * GROUP - 2.00) < 1e-9
GRAPHITE = tint("ink", 0.25)
BORE = 0.75                                   # cm, the inner radius of a barrel for 10 mL
PER_ML = 1 / (math.pi * BORE ** 2)            # cm of the scale for 1 mL
TOP, MOUTH, LEVEL = 9.4, 2.0, 3.2


def pencil(c, tip, dry, side):
    """A pencil with two points: `tip` is the wet one, `dry` the one with the clip."""
    (x0, y0), (x1, y1) = tip, dry
    long = math.hypot(x1 - x0, y1 - y0)
    u, n = ((x1 - x0) / long, (y1 - y0) / long), (-(y1 - y0) / long, (x1 - x0) / long)

    def at(s, h):
        return x0 + s * u[0] + h * n[0], y0 + s * u[1] + h * n[1]
    c.path([at(0.9, 0.3), at(long - 0.9, 0.3), at(long - 0.9, -0.3), at(0.9, -0.3)], closed=True, width=0.7,
           fill=tint(EURO1, 0.6))
    for a, b in ((0, 0.9), (long, long - 0.9)):
        c.path([at(a, 0), at(b, 0.3), at(b, -0.3)], closed=True, width=0.6, fill=tint(EURO1, 0.88))
        d = a + (b - a) * 0.45
        c.path([at(a, 0), at(d, 0.135), at(d, -0.135)], closed=True, width=0.6, fill=GRAPHITE)


@figure("p1-02-battery-setup", size=(FULL, 3.3), kind="apparatus",
        alt="A wide bowl with water. The wet point of the pencil on the left, joined to the negative pole of a 9 volt "
            "battery, is under the open wide end of a syringe barrel that stands in the water with its closed tip up. "
            "Bubbles rise into the barrel, and gas fills its upper part down to 4.8 mL. The pencil on the right is far "
            "from the barrel, its bubbles go into the air, and it is joined through a group of five resistors, side by side, "
            "to the positive pole. A meter is joined to the two ends of the group and shows 1.20 volts.")
def battery_setup(c):
    left, right = 2.6, 21.0
    c.path([(left, 0.25), (right, 0.25), (right, LEVEL), (left, LEVEL)], color=None, closed=True, fill=tint("accent", 0.86))
    c.path([(left, 4.2), (left, 0.25), (right, 0.25), (right, 4.2)], width=2.0)
    c.segment((left, LEVEL), (right, LEVEL), color="accent", width=0.8)
    pencil(c, (8.0, 0.8), (1.0, 5.6), 1)
    pencil(c, (15.6, 0.8), (22.6, 5.6), -1)
    # the barrel, its wide end open and under water, its tip closed with clay
    x = 8.0
    ch.glass.join(c, [ch.glass.tube((x, MOUTH), (x, TOP), BORE), ch.glass.tube((x, TOP - 0.1), (x, TOP + 0.9), 0.2)],
                  [((x - BORE, MOUTH), (x + BORE, MOUTH))])
    gas = TOP - 4.8 * PER_ML
    c.path([(x - BORE, MOUTH - 0.05), (x + BORE, MOUTH - 0.05), (x + BORE, gas), (x - BORE, gas)], color=None, closed=True,
           fill=tint("accent", 0.86))
    c.segment((x - BORE, gas), (x + BORE, gas), color="accent", width=1.1)
    for s in (-1, 1):
        c.segment((x + s * BORE, MOUTH), (x + s * (BORE + 0.45), MOUTH), width=1.6)
    for v in range(11):
        y = TOP - v * PER_ML
        c.segment((x + BORE, y), (x + BORE - (0.55 if v % 5 == 0 else 0.3), y), width=0.6)
    for v in (0, 5, 10):
        c.label((x + BORE, TOP - v * PER_ML), str(v), pos="right", size="footnotesize", tick=True)
    c.circle((x, TOP + 0.95), 0.42, width=0.7, fill=tint("#7C2D12", 0.45))
    for bx, by, r in ((8.1, 1.3, 0.1), (7.75, 1.75, 0.12), (8.2, 2.4, 0.13), (7.8, 3.2, 0.12), (8.25, 4.2, 0.14),
                      (7.7, 5.2, 0.13), (8.15, 6.0, 0.14),
                      (15.5, 1.4, 0.1), (15.7, 2.3, 0.12), (15.45, 2.9, 0.13)):
        c.circle((bx, by), r, width=0.6, fill="white")
    # the battery and the meter
    c.rounded_rect(12.0, 7.4, 14.6, 10.6, 0.2, width=1.0, fill=tint("ink", 0.88))
    for px in (12.7, 13.9):
        c.rounded_rect(px - 0.28, 10.6, px + 0.28, 10.95, 0.06, width=0.8, fill=tint("ink", 0.6))
    c.label((12.7, 10.15), "-", pos="center", gap=0)
    c.label((13.9, 10.15), "+", pos="center", gap=0)
    c.text((13.3, 8.7), "9 V")
    c.rounded_rect(16.0, 7.2, 19.0, 10.8, 0.25, width=1.0, fill=tint("ink", 0.88))
    c.rounded_rect(16.35, 9.1, 18.65, 10.4, 0.08, width=0.6, fill="white")
    c.text((17.5, 9.75), f"{0.060 * GROUP:.2f}")
    c.text((17.5, 8.3), "V")
    # five resistors, side by side, between two clips
    up, down, middle = 11.0, 7.0, 22.6
    for i in range(5):
        rx = middle + (i - 2) * 0.72
        c.path([(middle, up), (rx, up - 0.55), (rx, down + 0.55), (middle, down)], width=0.7)
        c.rounded_rect(rx - 0.24, 8.1, rx + 0.24, 9.9, 0.1, width=0.8, fill=tint(EURO1, 0.75))
    for y in (up, down):
        c.point((middle, y), r=2.4)
    # the wires
    c.path([(1.0, 5.6), (1.0, 12.1), (12.7, 12.1), (12.7, 10.95)], width=1.1)
    c.path([(13.9, 10.95), (13.9, 12.1), (22.6, 12.1), (22.6, 11.0)], width=1.1)
    c.path([(22.6, 7.0), (22.6, 5.6)], width=1.1)
    c.path([(17.5, 10.8), (17.5, 11.35), (20.3, 11.35), (20.3, 11.0), (22.6, 11.0)], width=0.8, color=MARK)
    c.path([(17.5, 7.2), (17.5, 6.6), (20.3, 6.6), (20.3, 7.0), (22.6, 7.0)], width=0.8, color=MARK)
    c.arrow((6.9, 12.5), (4.3, 12.5), color=MARK, width=1.3)
    c.text((6.9, 12.5), "electrons", pos="right", color=MARK)
    # the names
    c.text((1.0, 6.4), "negative pencil", pos="right", gap=5)
    c.text((22.6, 5.0), "positive", pos="right", gap=4)
    c.text((22.6, 4.1), "pencil", pos="right", gap=4)
    c.text((24.4, 9.4), "five", pos="right", gap=4)
    c.text((24.4, 8.5), "resistors", pos="right", gap=4)
    c.text((x + 0.42, TOP + 0.95), "clay", pos="right")
    c.text((x - BORE, 8.2), "hydrogen", pos="left")
    c.text((11.9, 2.4), "water with", pos="center")
    c.text((11.9, 1.5), "washing soda", pos="center")
    c.text((15.5, 3.9), "oxygen", pos="center")
