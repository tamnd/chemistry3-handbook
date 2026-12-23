"""P3, Chapter 3, fig:tab-loop, the still picture of interactive/p3-table-loop. A loop of three stations, and what an error in one side does."""

from _p3_03 import HEAT, STOCK, STRUT, WORK, grey, level, page, physics, step, tint, words

from chb.figlib import FULL, figure

ENDS, FIRE_ = 1.5 * -285.83, -382.8


@figure("p3-03-table-loop", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Left: three levels, the elements at 0, ammonia at minus 45.9 and nitrogen with liquid water at minus 428.7 kJ/mol, with the measured fire of minus 382.8 "
            "between the last two. Right: the formation value against the heat of burning, a falling line; the point for 382.8 stands at minus 45.9.")
def loop(c):
    page(c, FULL, 3.0)
    y = lambda h: 6.5 + 5.2 * h / 428.7
    level(c, 0.3, 6.5, y(0))
    words(c, 0.3, y(0) + 0.42, r"$\frac{1}{2}\mathrm{N_2} + \frac{3}{2}\mathrm{H_2}$, the elements", STOCK, pos="right")
    a = ENDS - FIRE_
    level(c, 3.4, 6.5, y(a))
    words(c, 6.5, y(a) - 0.38, r"$\mathrm{NH_3(g)}$", pos="left")
    level(c, 0.3, 6.5, y(ENDS))
    words(c, 3.4, y(ENDS) - 0.42, r"$\frac{1}{2}\mathrm{N_2} + \frac{3}{2}\mathrm{H_2O(l)}$")
    step(c, 1.0, y(0), y(ENDS), "$-428.7$", colour=STOCK)
    step(c, 4.0, y(a), y(ENDS), "$-382.8$", colour=HEAT)
    words(c, 4.12, y(-215) - 0.75, "measured", HEAT, pos="right")
    c.arrow((3.4, y(0)), (3.4, y(a)), color=WORK, width=1.6)
    c.text((3.25, y(a / 2) - 0.03), STRUT + f"${a:.1f}$", color=WORK, pos="left", gap=0)
    f = physics.Frame(c, (376, 390), (-55, -37), box=(8.7, 1.3, 13.1, 6.5))
    f.axes("", "", "", "", xticks=(376, 380, 384, 388), yticks=(-55, -50, -45, -40))
    c.path([tuple(f(376, -46.29)), tuple(f(390, -46.29)), tuple(f(390, -45.59)), tuple(f(376, -45.59))], closed=True, fill=tint(WORK, 0.75), color=None)
    c.segment(tuple(f(376, ENDS + 376)), tuple(f(390, ENDS + 390)), color=WORK, width=1.8)
    p = f(-FIRE_, a)
    c.circle(tuple(p), 0.12, n=24, fill=HEAT, color="ink", width=0.8)
    words(c, *f(379.7, -44.55), "the table", WORK, size="footnotesize")
    grey(c, 7.6, 7.0, "formation value", pos="right")
    words(c, 10.9, 0.45, "measured heat of burning")
