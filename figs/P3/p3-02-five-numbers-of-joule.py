"""P3, Chapter 2, fig:acc-five-numbers. The five results of 1850 in J/(g K) (data/P3/joule-1850, last column)."""

from _p3 import STRUT, page, tint
from _p3_01 import rows
from _p3_02 import COOL, HOT, STEEL, WATER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W, H = FULL, 2.45
FIVE = rows("data/P3/joule-1850/extract/five-series.csv")
FACTOR = 0.3048 * 9.80665 * 9 / 5 / 1000                         # foot-pounds for one pound and 1 °F, to J/(g K)
VALUES = [r["in_vacuo_ft_lb"] * FACTOR for r in FIVE]
assert [round(v, 3) for v in VALUES] == [4.157, 4.158, 4.172, 4.175, 4.164]


@figure("p3-02-five-numbers-of-joule", size=(W, H), kind="graph",
        alt="Five points on a scale from 4.10 to 4.20 joules for one gram and one kelvin. Water with a brass paddle: 4.157. Mercury with an iron paddle: 4.158 and 4.172. Iron rubbed on iron: 4.175 and "
            "4.164. A dashed line marks the value of today, 4.19.")
def five(c):
    page(c, W, H)
    f = ph.Frame(c, (4.10, 4.20), (0, 5), box=(5.3, 1.0, 12.9, 5.5))
    for t in (4.10, 4.12, 4.14, 4.16, 4.18, 4.20):
        c.segment(f(t, 0), f(t, 5), color="light", width=0.5, layer=0)
        c.text((f(t, 0)[0], 0.72), STRUT + f"{t:.2f}")
    c.segment(f(4.10, 0), f(4.20, 0), color="ink", width=1.0)
    c.text((9.1, 0.25), STRUT + "J for 1 g of water and 1 K", color="mutedtext")
    c.segment(f(4.19, 0), f(4.19, 5), color=HOT, width=1.4, dash="dashed")
    c.text((f(4.19, 5)[0], 5.78), STRUT + "today 4.19", color=HOT)
    names = {"water": ("water, brass paddle", WATER), "mercury": ("mercury, iron paddle", COOL), "iron": ("iron on iron", STEEL)}
    for k, (r, v) in enumerate(zip(FIVE, VALUES, strict=True)):
        y = 4.5 - k
        word, colour = names[next(n for n in names if n in r["rubbed"])]
        c.text((5.1, f(4.1, y)[1]), STRUT + f"{word}, {int(r['experiments'])} times", pos="left", gap=0)
        c.segment(f(4.10, y), f(v, y), color=tint(colour, 0.55), width=1.0)
        c.point(f(v, y), color=colour, r=3.6)
        c.text(f(v, y), STRUT + f"{v:.3f}", pos="right", gap=5, color=colour)
