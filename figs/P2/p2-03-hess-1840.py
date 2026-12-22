"""P2, Chapter 3, fig:hea-hess-1840. The four sums of Hess (Annalen der Physik 126, 385, section 18), as stacked bars."""

from _p2_03 import HEAT_OUT, WATER

from chb.figlib import WIDE, figure, tint

# water for each H2SO4, heat with water before, heat with ammonia: calories for each gram of SO3, as printed in 1840
ROWS = [(0, 0.0, 595.8), (1, 77.8, 518.9), (2, 116.7, 480.5), (5, 155.6, 446.2)]
SUMS = [round(a + b, 1) for _, a, b in ROWS]
assert SUMS == [595.8, 596.7, 597.2, 601.8] and round(sum(SUMS) / 4, 1) == 597.9
K = 0.0135               # units of the drawing for one calorie


@figure("p2-03-hess-1840", size=(WIDE, 2.7), kind="graph",
        alt="Four horizontal bars, each of two parts: the heat with water before, and the heat with ammonia. The first part "
            "grows from 0 to 155.6 and the second shrinks from 595.8 to 446.2. All four bars end near 600: at 595.8, 596.7, "
            "597.2 and 601.8.")
def hess_1840(c):
    c.view(-1.6, 9.8, -1.5, 4.9)
    for i, (water, before, after) in enumerate(ROWS):
        y = 3.6 - 1.15 * i
        for x0, x1, colour, value in ((0, before, WATER, before), (before, before + after, HEAT_OUT, after)):
            if x1 > x0:
                c.path([(K * x0, y), (K * x1, y), (K * x1, y + 0.75), (K * x0, y + 0.75)], closed=True, color=colour, width=0.8,
                       fill=tint(colour, 0.7))
                c.label((K * (x0 + x1) / 2, y + 0.375), f"{value:.1f}", pos="center")
        c.label((-0.35, y + 0.375), str(water), pos="left", gap=0)
        c.label((K * (before + after) + 0.15, y + 0.375), f"{before + after:.1f}", pos="right", gap=0)
    c.text((-0.35, 4.65), "water", pos="left", gap=0)
    c.text((K * 78, 4.65), "with water", color=WATER, pos="center")
    c.text((K * 380, 4.65), "with ammonia", color=HEAT_OUT, pos="center")
    c.text((K * 600 + 0.15, 4.65), "sum", pos="right", gap=0)
    c.arrow((0, -0.25), (K * 670, -0.25), width=0.8)
    for x in range(0, 601, 200):
        c.segment((K * x, -0.25), (K * x, -0.4), width=0.6)
        c.label((K * x, -0.4), str(x), pos="below", size="footnotesize", tick=True)
    c.text((K * 300, -1.25), "heat, calories for each gram of sulfur trioxide", pos="center")
