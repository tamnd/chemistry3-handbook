"""P3, Chapter 8, fig:fug-problem-two. Carbon dioxide at 321.25 K: measured points, van der Waals, Peng and Robinson."""

from _p3_08 import HEAT, LINES, R, WORK, dot, line, page, peng, physics, press, words

from chb.figlib import FULL, figure

W = 0.95 * FULL
T = 321.25
B = R * 304.1282 / 8 / 73.77298                 # from the critical point: 3.66 and 0.0428
A = 27 * R * 304.1282 * B / 8


def waals(v):
    return R * T / (v - B) - A / v ** 2


@figure("p3-08-problem-two-equations", size=(W, 3.4), aspect="auto", kind="graph",
        alt="Pressure against volume of carbon dioxide at 48.1 degrees, 0.06 to 0.42 L/mol. Measured points climb from 50 bar at 0.41 to 115 bar at 0.076. The curve of Peng and Robinson stays within 3 percent of them "
            "above 0.10 L/mol. That of van der Waals lies lower near 0.12 L/mol, crosses the points at 0.10 and shoots up to 148 bar at 0.08.")
def two(c):
    page(c, W, 3.4)
    f = physics.Frame(c, (0.05, 0.42), (40, 160), box=(1.2, 1.1, 12.2, 7.7))
    f.axes("", "", "", "", xticks=(0.08, 0.1, 0.12, 0.15, 0.2, 0.25, 0.3, 0.4), xticklabels=["0.08", "0.10", "0.12", "0.15", "0.20", "0.25", "0.30", "0.40"], yticks=(40, 60, 80, 100, 120, 140, 160))
    a, b = peng("CO2", T)
    for v, w, q in ((0.08, 147.6, 118.2), (0.1, 101.7, 103.7), (0.12, 92.3, 96.6), (0.15, 86.8, 88.7), (0.2, 78.5, 77.8)):
        assert abs(waals(v) - w) < 0.06 and abs(press(v, T, a, b) - q) < 0.06, (v, waals(v), press(v, T, a, b))
    vs = [0.055 + 0.365 * k / 400 for k in range(401)]
    line(c, f, [(v, waals(v)) for v in vs], HEAT, 1.8)
    line(c, f, [(v, press(v, T, a, b)) for v in vs], WORK, 1.8)
    n = 0
    for p, v, _ in LINES["CO2", T]:
        if 45 <= p <= 160 and v < 0.42:
            n += 1
            dot(c, f(v, p), "ink", 0.075)
    assert n == 27
    words(c, 7.3, 6.6, "van der Waals", HEAT, pos="right")
    words(c, 7.3, 6.05, "Peng and Robinson", WORK, pos="right")
    words(c, 7.3, 5.5, "measured", pos="right")
    for y, col in ((6.6, HEAT), (6.05, WORK)):
        c.segment((6.5, y), (7.15, y), color=col, width=1.8)
    dot(c, (6.85, 5.5), "ink", 0.075)
    words(c, 0.1, 8.15, "pressure in bar", "mutedtext", pos="right")
    words(c, 6.7, 0.35, "volume of one mole in L")
