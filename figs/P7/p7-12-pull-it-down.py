"""P7, Chapter 12, fig:pou-pull-it-down. Four stages of a current from outside. The interactive twin is interactive/pull-it-down."""

from _p7 import STRUT, page
from _p7_06 import bar
from _p7_12 import CEILING, MARK, OXIDIZED, dissolve, minus, rest, tint, current, TAKER, say

from chb.figlib import FULL, figure

STAGES = (rest(CEILING), rest(CEILING / 2), -0.536, -0.60)
assert [round(dissolve(e), 1) for e in STAGES] == [21.6, 10.8, 4.2, 1.2]


@figure("p7-12-pull-it-down", size=(FULL, 3.0), kind="graph",
        alt="Left: the rising line of iron with four points from -0.453 down to -0.60 volts, under the level line of oxygen. Right: four bars of the same height, 21.6. The full part, iron, "
            "shrinks from 21.6 to 10.8, 4.2 and 1.2, and the open part, the wire, grows.")
def pull(c):
    page(c, FULL, 3.0)
    f = current(c, (1.5, 1.2, 6.3, 6.7), xr=(-0.65, -0.4), xt=(-0.6, -0.5, -0.4), yr=(-0.5, 2), yt=(0, 1, 2))
    f.lines(c, left=-0.65, right=-0.4)
    for k, e in enumerate(STAGES):
        p = f.at(e, dissolve(e))
        c.circle(p, 0.12, color="accent", fill="accent", layer=MARK)
        say(c, p, f"{k + 1}", pos="below right", gap=3)
        x, y0, h = 7.6 + 1.5 * k, 2.0, 3.9 / CEILING
        j = dissolve(e)
        bar(c, x, y0, x + 0.85, y0 + h * j, OXIDIZED, tint(OXIDIZED, 0.35))
        if k:
            bar(c, x, y0 + h * j, x + 0.85, y0 + h * CEILING, OXIDIZED, "white")
        c.text((x + 0.42, y0 - 0.32), STRUT + f"{k + 1}")
        c.text((x + 0.42, y0 - 0.8), STRUT + f"{j:.1f}")
        c.text((x + 0.42, y0 - 1.28), STRUT + minus(e, ".2f") + " V")
    c.text((10.3, 6.45), STRUT + "open: the wire pays, full: iron pays")
    assert TAKER
