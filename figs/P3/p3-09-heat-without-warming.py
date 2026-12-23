"""P3, Chapter 9, fig:ice-heat-steps. The temperature of one mole of water against the heat that it takes, at 1 atm."""

from _p3_09 import CP_ICE, CP_WATER, HEAT, ICE, STEAM, WATER, dot, draw, graph, page, words

from chb.figlib import FULL, figure

MELT, BOIL = 6.01, 40.65


@figure("p3-09-heat-without-warming", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Temperature against heat for one mole of water. From minus 20 to 0 degrees with 0.75 kilojoules, flat at 0 degrees for 6.01, up to 100 degrees with 7.53, then flat at 100 degrees for 40.65, by far the longest part.")
def steps(c):
    page(c, FULL, 2.9)
    pts = [(0.0, -20.0)]
    for dq, t in ((CP_ICE * 20 / 1000, 0), (MELT, 0), (CP_WATER * 100 / 1000, 100), (BOIL, 100)):
        pts.append((pts[-1][0] + dq, float(t)))
    assert round(pts[-1][0], 1) == 54.9 and round(100 * BOIL / pts[-1][0]) == 74, pts
    f = graph(c, (0, 58), (-20, 120), (1.35, 1.15, 12.9, 6.7), (0, 10, 20, 30, 40, 50), (-20, 0, 20, 40, 60, 80, 100), "heat in kJ", "temperature in °C", left=1.2)
    for k, col in enumerate((ICE, ICE, WATER, WATER)):
        draw(c, f, pts[k:k + 2], col, 2.6)
    draw(c, f, pts[1:3], HEAT, 2.6)
    draw(c, f, pts[3:5], HEAT, 2.6)
    for p in pts:
        dot(c, f(*p), "ink", 0.07)
    words(c, *f(1.4, -14.5), "ice, 0.75 kJ", ICE, pos="right")
    words(c, *f(7.6, 8.5), "melting, 6.01 kJ", HEAT, pos="right")
    words(c, *f(11.8, 50), "water, 7.53 kJ", WATER, pos="right")
    words(c, *f(34.6, 109), "boiling, 40.65 kJ", HEAT)
    words(c, *f(34.6, 90), "the temperature waits", "mutedtext")
    words(c, *f(54.6, 90), "all steam", STEAM)
