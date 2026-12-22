"""F2, Chapter 7, fig:cry-cool-the-sugar. 100 g of sugar in 40 g of water at 50, 35 and 20 degrees. The moving figure is interactive/cool-the-sugar."""

from _f2_07 import tint
from _f2_07_curves import SUGAR, SUGAR_COLOUR, at

from chb.figlib import FULL, figure

SUGAR_IN, W = 100.0, 40.0
STEPS = [(t, min(SUGAR_IN, at(SUGAR, t) * W / 100)) for t in (50, 35, 20)]
assert [round(s, 1) for _, s in STEPS] == [100.0, 91.4, 81.6]


@figure("f2-07-cool-the-sugar", size=(FULL, 1.9), kind="graph",
        alt="Three horizontal bars of 100 grams of sugar in 40 grams of water. At 50 degrees all of it is dissolved. At 35 degrees 91.4 grams are dissolved and 8.6 grams are crystals. "
            "At 20 degrees 81.6 grams are dissolved and 18.4 grams are crystals.")
def cool(c):
    c.view(-2.6, 21.5, -0.5, 5.6)
    k = 0.16
    for i, (t, s) in enumerate(STEPS):
        y = 3.4 - 1.7 * i
        c.path([(0, y), (k * s, y), (k * s, y + 1.1), (0, y + 1.1)], closed=True, fill=tint(SUGAR_COLOUR, 0.35), color=SUGAR_COLOUR, width=0.8)
        if s < SUGAR_IN:
            c.path([(k * s, y), (k * SUGAR_IN, y), (k * SUGAR_IN, y + 1.1), (k * s, y + 1.1)], closed=True, fill=tint(SUGAR_COLOUR, 0.85), color=SUGAR_COLOUR, width=0.8)
        c.text((-0.3, y + 0.55), f"{t} °C", pos="left", gap=0)
        c.text((k * s / 2, y + 0.55), f"{s:.1f} g dissolved" if s < SUGAR_IN else "all 100 g dissolved", gap=0, size="small")
        c.text((k * SUGAR_IN + 0.4, y + 0.55), f"{SUGAR_IN - s:.1f} g crystals" if s < SUGAR_IN else "no crystals", pos="right", gap=0)
    c.segment((k * 100, -0.2), (k * 100, 4.9), color="muted", width=0.6, dash="dashed")
