"""P3, Chapter 5, fig:low-problem-glass. The heat capacity of an invented substance as crystal, liquid and glass."""

from _p3_05 import HEAT, WORK, YAXIS, curve, draw, page, physics, top, words

from chb.figlib import WIDE, figure


def crystal(T):
    return 70 * T**3 / (T**3 + 80**3)


@figure("p3-05-problem-glass", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="Heat capacity against temperature from 0 to 260 K. The full line of the crystal climbs to 66 at 200 K, jumps to 126 and goes on as the liquid. A dashed line goes on from the liquid down to 140 K, 60 above the crystal, and "
            "falls there to the line of the crystal.")
def glass(c):
    page(c, WIDE, 3.0)
    f = physics.Frame(c, (0, 268), (0, 145), box=(1.1, 1.1, 10.5, 6.75))
    f.axes("", "", "", "", xticks=(0, 50, 100, 140, 200, 250), yticks=(0, 20, 40, 60, 80, 100, 120, 140))
    draw(c, f, [*curve(crystal, 0, 200), *((T, y + 60) for T, y in curve(crystal, 200, 262, 40))], HEAT)
    low = curve(crystal, 0, 140)
    draw(c, f, [(T, y - 2.2) for T, y in low if T > 20], WORK, 1.4, "dashed")
    draw(c, f, [(140, crystal(140)), *((T, y + 60) for T, y in curve(crystal, 140, 200, 60))], WORK, dash="dashed")
    assert round(crystal(200)) == 66
    words(c, *f(170, 54), "crystal", HEAT)
    words(c, *f(232, 137), "liquid", HEAT)
    words(c, *f(134, 110), "liquid, cooled too fast", WORK, pos="left")
    words(c, *f(84, 29), "glass", WORK, pos="right")
    top(c, 7.2, YAXIS)
    words(c, 5.8, 0.35, "temperature in K")
