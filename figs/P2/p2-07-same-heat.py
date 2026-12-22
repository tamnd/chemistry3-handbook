"""P2, Chapter 7, fig:cat-same-heat. The heat of one cup in 1, 2 and 4 minutes: three blocks of the same area."""

from _p2_07 import HEAT, YEAST

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as pl

HEAT_J = 1000 * 100 * 0.030 / 34.01 * -HEAT            # J from 100 g of 3 percent peroxide
BLOCKS = ((1, 0.0, "1 min"), (2, 2.0, "2 min"), (4, 5.0, "4 min"))
WATT = {m: HEAT_J / (60 * m) for m, _, _ in BLOCKS}
assert round(HEAT_J, -1) == 8350 and [round(WATT[m]) for m in (1, 2, 4)] == [139, 70, 35]
assert round(365.25 * 24 * 60 / 1e5, 1) == 5.3         # km, a year when one minute is 1 cm long


@figure("p2-07-same-heat", size=(WIDE, 2.2), kind="graph",
        alt="Three blocks: 139 watts for 1 minute, 70 watts for 2 minutes and 35 watts for 4 minutes. Each block has the same "
            "area, 8.35 kilojoules.")
def same_heat(c):
    f = pl.Frame(c, (0, 9.4), (0, 160), box=(0, 0, 5.0, 2.2))
    f.axes("", r"\mathrm{power}", "", "W", xticks=(), yticks=(0, 50, 100))
    for m, x, words in BLOCKS:
        w = WATT[m]
        f.c.path([f(x, 0), f(x + m, 0), f(x + m, w), f(x, w)], closed=True, color=YEAST, width=1.1, fill=tint(YEAST, 0.7))
        c.text(f(x + m / 2, 0), words, pos="below", gap=5)
        c.text(f(x + m / 2, w), f"{w:.0f} W", pos="above", gap=4, color=YEAST)
        c.text(f(x + m / 2, 24), "8.35" if m == 1 else "8.35 kJ", pos="center")
        if m == 1:
            c.text(f(x + m / 2, 8), "kJ", pos="center")
