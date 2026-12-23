"""S14, Chapter 10, fig:ice-three-that-leave. How far four small molecules boil from the line of their family."""

from _s14 import page
from _s14_10 import FAMILY, GAP, TINT, celsius, deg, line

from chb.figlib import FULL, figure, tint


@figure("s14-10-three-that-leave", size=(FULL, 2.7), kind="graph",
        alt="Four bars from a zero line, the line of the family. Methane 18 degrees below it, ammonia 93 degrees above, water 193 above, hydrogen fluoride 132 above.")
def leave(c):
    page(c, FULL, 2.7)
    x0, k = 5.1, 7.3 / 200
    for d in (0, 50, 100, 150, 200):
        c.segment((x0 + k * d, 1.05), (x0 + k * d, 5.95), color="ink" if d == 0 else "light", width=1.1 if d == 0 else 0.8)
        c.text((x0 + k * d, 0.75), str(d), size="small")
    c.text((x0 + 3.65, 0.28), "degrees above the line of the family", size="small")
    for j, (g, formula) in enumerate(((14, "CH$_4$"), (15, "NH$_3$"), (16, "H$_2$O"), (17, "HF"))):
        y, d = 5.35 - 1.15 * j, GAP[g]
        name = FAMILY[g][0]
        c.text((0.25, y + 0.2), formula, pos="right", gap=0)
        c.text((0.25, y - 0.24), f"{deg(celsius(name))}, line {deg(line(g)(2))}", pos="right", gap=0, size="footnotesize", color="mutedtext")
        c.polygon([(x0, y - 0.3), (x0 + k * d, y - 0.3), (x0 + k * d, y + 0.3), (x0, y + 0.3)], fill=tint(TINT[g], 0.45), color=TINT[g], width=0.9)
        c.text((x0 + k * max(d, 0) + 0.15, y), (f"+{d:.0f}" if d > 0 else rf"$-${-d:.0f}"), pos="right", gap=0)
    c.text((x0, 6.35), "0: on the line", size="small")
