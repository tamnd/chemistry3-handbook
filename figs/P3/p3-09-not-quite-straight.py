"""P3, Chapter 9, fig:ice-not-quite. The heat of vaporization of water, the number Z of its vapour less liquid, and their quotient."""

from _p3_09 import HEAT, LINES, R, STEAM, WATER, draw, graph, page, words

from chb.figlib import FULL, figure

TC = 647.10


@figure("p3-09-not-quite-straight", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Two graphs against temperature from 273 to 647 kelvin. Upper one: the heat of vaporization falls from 45 to zero at the critical point, while the quotient of heat and Z stays between 38 and 45. Lower one: Z falls from 1 to zero.")
def quotient(c):
    page(c, FULL, 3.6)
    rows = [(T, hv - hl, p * 1e5 * (vv - vl) * 1e-3 / (R * T)) for T, p, vl, vv, hl, hv in LINES["water"]]
    q = [(T, h / z) for T, h, z in rows]
    assert round(q[0][1], 1) == 45.1 and round(min(v for _, v in q), 1) == 38.4 and round(q[-1][1], 1) == 41.5, (q[0], min(v for _, v in q), q[-1])
    f = graph(c, (273, 660), (0, 50), (1.2, 4.0, 10.2, 8.35), (300, 400, 500, 600), (0, 10, 20, 30, 40, 50), "", "heat in kJ/mol", left=1.05)
    g = graph(c, (273, 660), (0, 1.1), (1.2, 1.15, 10.2, 3.1), (300, 400, 500, 600), (0, 0.5, 1.0), "temperature in K", "", left=1.05, yticklabels=("0", "0.5", "1"))
    for fr, hi in ((f, 50), (g, 1.1)):
        draw(c, fr, [(TC, 0), (TC, hi)], "muted", 0.9, "dashed")
    draw(c, f, [(T, h) for T, h, _ in rows] + [(TC, 0)], HEAT, 2.4)
    draw(c, f, q, STEAM, 2.4, "dashed")
    draw(c, g, [(T, z) for T, _, z in rows] + [(TC, 0)], WATER, 2.4)
    words(c, 10.4, f(0, 41.5)[1], r"$\Delta_\mathrm{vap}H/Z$", STEAM, pos="right")
    words(c, *f(480, 23), r"$\Delta_\mathrm{vap}H$", HEAT)
    words(c, *g(430, 0.45), r"$Z$", WATER)
    words(c, 10.4, 2.6, "critical point", "mutedtext", pos="right")
    words(c, 10.4, 2.1, "647 K", "mutedtext", pos="right")
