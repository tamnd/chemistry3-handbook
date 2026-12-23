"""P3, Chapter 9, fig:ice-moved-crossing. The potentials of ice and water near 0 degrees at 1 bar and at 200 bar, against water at 1 bar."""

from _p3_09 import ICE, WATER, WORK, curve, dot, draw, graph, page, words

from chb.figlib import FULL, figure

DS, V_ICE, V_WATER, DP = 22.0, 19.65e-6, 18.02e-6, 199e5


@figure("p3-09-pressure-moves-the-crossing", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Two pairs of lines from minus 3 to plus 1.5 degrees. At 1 bar the flat line of water is at zero and the line of ice climbs through it at 0 degrees. At 200 bar water lies at 359 and ice climbs through it at minus 1.5 degrees.")
def crossing(c):
    page(c, FULL, 3.3)
    ice, wat = V_ICE * DP, V_WATER * DP
    move = -(ice - wat) / DS
    assert (round(ice), round(wat), round(move, 1)) == (391, 359, -1.5), (ice, wat, move)
    f = graph(c, (-3, 1.5), (-100, 460), (1.35, 1.15, 10.0, 7.7), (-3, -2, -1, 0, 1), (0, 100, 200, 300, 400), "temperature in °C", r"$\mu$ \strut in J/mol, against water at 1 bar", left=1.2)
    for base_i, base_w, t0 in ((0.0, 0.0, 0.0), (ice, wat, move)):
        for a, b, wi, ww in ((-3, t0, 2.8, 1.0), (t0, 1.5, 1.0, 2.8)):
            draw(c, f, curve(lambda t, q=base_i: q + DS * t, a, b, 2), ICE, wi)
            draw(c, f, curve(lambda t, q=base_w: q, a, b, 2), WATER, ww)
        dot(c, f(t0, base_w), "ink", 0.1)
        c.path([tuple(f(t0, base_w)), tuple(f(t0, -100))], color="muted", width=0.7, dash="dashed")
    c.arrow(tuple(f(-0.06, -72)), tuple(f(move + 0.06, -72)), color=WORK, width=1.6)
    words(c, *f(-0.75, -48), "1.5 K", WORK)
    c.arrow(tuple(f(1.2, 12)), tuple(f(1.2, wat - 12)), color=WATER, width=1.0)
    c.arrow(tuple(f(0.8, DS * 0.8 + 12)), tuple(f(0.8, ice + DS * 0.8 - 14)), color=ICE, width=1.0)
    words(c, *f(1.25, 180), "$+359$", WATER, pos="right")
    words(c, *f(0.75, 180), "$+391$", ICE, pos="left")
    words(c, 10.25, f(0, 385)[1], "200 bar", pos="right")
    words(c, 10.25, f(0, 12)[1], "1 bar", pos="right")
    words(c, *f(-2.6, 300), "ice", ICE)
    words(c, *f(-2.6, 385), "water", WATER)
    words(c, *f(-2.6, -80), "ice", ICE)
    words(c, *f(-2.6, 25), "water", WATER)
