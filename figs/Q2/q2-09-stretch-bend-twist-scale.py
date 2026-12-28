"""Q2, Chapter 9, fig:spr-scale. What ten kilojoules per mole do to a bond, an angle and a twist."""

from _q2_09 import FIELD, FULL, GREY, MARK, acos, cos, degrees, graph, page, radians, sqrt, through, words

from chb.figlib import figure


@figure("q2-09-stretch-bend-twist-scale", size=(FULL, 2.55), kind="graph",
        alt="Three graphs with the same height of energy, 0 to 20 kilojoules per mole, and a dashed line at 10. A bond of two carbon "
            "atoms meets the line at 8.7 picometres to each side, an angle at 10 degrees to each side, and the twist of ethane only "
            "at 49 degrees from its valley.")
def fig(c):
    page(c, FULL, 2.55)
    stretch, bend, top = 0.1313, 0.0935, 10.85
    curves = (("stretch of CC", "pm from rest", (-15, 15), (-10, 0, 10), lambda x: stretch * x * x, sqrt(10 / stretch)),
              ("bend of CCC", "degrees from rest", (-15, 15), (-10, 0, 10), lambda x: bend * x * x, sqrt(10 / bend)),
              ("twist of ethane", "degrees from the valley", (-60, 60), (-60, -30, 0, 30, 60), lambda x: top / 2 * (1 - cos(3 * radians(x))),
               degrees(acos(1 - 20 / top)) / 3))
    assert [round(v[5], 1) for v in curves] == [8.7, 10.3, 49.2]
    for i, (name, unit, xr, xt, g, at) in enumerate(curves):
        x0 = 1.05 + 4.25 * i
        f = graph(c, (x0, 1.35, x0 + 3.45, 4.95), xr, (0, 20), xt, (0, 10, 20), unit, "", over=0.1, xat=0, yat=xr[0])
        words(c, x0 + 1.72, 5.95, name)
        if i == 0:
            words(c, x0 - 0.6, 5.45, "kJ/mol", pos="right")
        c.segment(f(xr[0], 10), f(xr[1], 10), color=GREY, width=0.8, dash="dashed")
        n = 160
        through(c, f, [(xr[0] + (xr[1] - xr[0]) * j / n, g(xr[0] + (xr[1] - xr[0]) * j / n)) for j in range(n + 1)], width=1.8)
        for s in (-1, 1):
            c.circle(f(s * at, 10), 0.08, color=FIELD, width=0.6, fill=FIELD, layer=MARK)
            c.segment(f(s * at, 10), f(s * at, 0), color=FIELD, width=0.7, dash="dashed")
