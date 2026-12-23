"""O1, Chapter 7, fig:hil-higher-gains-more. From 25 to 35 °C, for four activation energies."""

import math

from _o1_07 import HILL, R, page, tint

from chb.figlib import WIDE, figure

ROWS = ((25, "25"), (50, "50"), (75.4, "75"), (100, "100"))


def gain(e):
    return math.exp(e / R * (1 / 298.15 - 1 / 308.15))


assert [f"{gain(e):.1f}" for e, _ in ROWS] == ["1.4", "1.9", "2.7", "3.7"]


@figure("o1-07-higher-gains-more", size=(WIDE, 2.2), kind="graph",
        alt="Four pairs of bars, the rate at 25 degrees as one and the rate at 35 degrees beside it. For activation energies of 25, 50, 75 and 100 kilojoule per "
            "mole the second bar is 1.4, 1.9, 2.7 and 3.7 times as high.")
def bars(c):
    page(c, WIDE, 2.2)
    foot, one = 1.15, 0.95
    c.segment((0.3, foot), (10.4, foot), color="ink", width=0.6)
    for k, (e, name) in enumerate(ROWS):
        x = 0.8 + 2.5 * k
        for i, (h, ink) in enumerate(((1, "#6B7280"), (gain(e), "#BE123C"))):
            c.path([(x + 0.75 * i, foot), (x + 0.75 * i + 0.65, foot), (x + 0.75 * i + 0.65, foot + one * h), (x + 0.75 * i, foot + one * h)],
                   closed=True, color=ink, width=0.8, fill=tint(ink, 0.6))
        c.label((x + 1.075, foot + one * gain(e)), f"\\times {gain(e):.1f}", pos="above", gap=2, tick=True)
        c.label((x + 0.7, foot), f"{name}", pos="below", gap=3, tick=True)
    c.text((5.4, 0.2), "activation energy (kJ/mol)", pos="center")
    c.text((0.4, 5.15), "grey: 25 °C, red: 35 °C", pos="right", gap=0, color="mutedtext")
