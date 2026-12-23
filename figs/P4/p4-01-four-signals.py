"""P4, Chapter 1, fig:rat-four-signals. Scale, gauge, photometer, electrode: what each of them counts, and its trap."""

import math

from _p4_01 import FORWARD, FULL, HIDDEN, USED, WATER, card, cup, lines, page, tint

from chb.figlib import figure

NAMES = ("a scale", "a gauge", "a photometer", "an electrode")
COUNTS = (("the mass", "in the cup"), ("all molecules", "of the gas"), ("what takes", "light away"), ("the logarithm", "of one ion"))
TRAPS = (("gas that is made", "and still there"), ("a pair counts", "as one"), ("a second colour",), ("not a sum",))


@figure("p4-01-four-signals", size=(FULL, 2.9), kind="graph",
        alt="Four instruments side by side. A scale counts the mass in the cup; its trap is gas that is made and still there. A gauge "
            "counts all molecules of the gas; its trap is that a pair counts as one. A photometer counts what takes light away; its "
            "trap is a second colour. An electrode shows the logarithm of the concentration of one ion; its trap is that it is not a sum.")
def four(c):
    page(c, FULL, 2.9)
    w = 3.25
    for i in range(4):
        x0 = 0.05 + i * 3.37
        x = x0 + w / 2
        sums = i < 3
        card(c, x0, 0.1, x0 + w, 7.25, FORWARD if sums else HIDDEN, "white")
        c.text((x, 6.85), NAMES[i], pos="center")
        lines(c, x, 2.95, *COUNTS[i], pos="center")
        lines(c, x, 1.15, *TRAPS[i], pos="center", color="muted")
        c.text((x, 1.65), "trap", pos="center", color=HIDDEN)
        c.text((x, 3.45), "counts", pos="center", color=FORWARD)
    y = 5.2
    cup(c, 1.67, 3.95, 1.1, "148.75 g", fizz=6, tablet=0.7)
    x = 5.04
    c.circle((x, y + 0.2), 0.85, width=1.0, fill="white")
    for k in range(9):
        a = math.radians(225 - 270 * k / 8)
        c.segment((x + 0.68 * math.cos(a), y + 0.2 + 0.68 * math.sin(a)), (x + 0.8 * math.cos(a), y + 0.2 + 0.8 * math.sin(a)), width=0.7)
    a = math.radians(70)
    c.arrow((x, y + 0.2), (x + 0.58 * math.cos(a), y + 0.2 + 0.58 * math.sin(a)), width=1.1)
    c.path([(x - 0.15, y - 0.62), (x - 0.15, y - 1.1), (x + 0.15, y - 1.1), (x + 0.15, y - 0.62)], width=0.8)
    x = 8.41
    c.arrow((x - 1.4, y), (x - 0.42, y), width=2.4, color=USED)
    c.path([(x - 0.35, y + 1.0), (x - 0.35, y - 0.9), (x + 0.35, y - 0.9), (x + 0.35, y + 1.0)], width=1.0, fill=tint(USED, 0.72))
    c.arrow((x + 0.42, y), (x + 1.15, y), width=0.9, color=USED)
    c.path([(x + 1.18, y + 0.35), (x + 1.4, y + 0.35), (x + 1.4, y - 0.35), (x + 1.18, y - 0.35)], closed=True, width=0.8,
           fill=tint("ink", 0.8))
    x = 11.78
    c.path([(x - 0.75, y - 0.1), (x - 0.75, y - 1.05), (x + 0.75, y - 1.05), (x + 0.75, y - 0.1)], closed=True, color=None,
           fill=tint(WATER, 0.8))
    c.path([(x - 0.75, y + 0.35), (x - 0.75, y - 1.05), (x + 0.75, y - 1.05), (x + 0.75, y + 0.35)], width=1.0)
    c.path([(x - 0.12, y + 0.75), (x - 0.12, y - 0.7), (x + 0.12, y - 0.7), (x + 0.12, y + 0.75)], closed=True, width=0.8, fill="white")
    c.circle((x, y - 0.72), 0.16, width=0.8, fill=tint(FORWARD, 0.75))
    c.path([(x, y + 0.75), (x, y + 1.0), (x + 0.4, y + 1.0)], width=0.8)
    card(c, x + 0.4, y + 0.72, x + 1.5, y + 1.25, "ink", "white", r=0.05)
    c.text((x + 0.95, y + 0.985), "mV", pos="center", tick=True)
