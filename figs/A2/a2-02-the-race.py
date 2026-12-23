"""A2, Chapter 2, fig:mas-the-race. Time against distance for four ions with the same energy, and the end of the track enlarged."""

from _a2_02 import FULL, GREY, MASS, STRUT, figure, flight, page

IONS = ((43, "43 u", "solid"), (44, "44 u", "dashed"), (45, "45 u", "dotted"), (58, "58 u", "solid"))


@figure("a2-02-the-race", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Left: time in microseconds goes up and the distance from 0 to 1 metre goes to the right. Four straight lines start at "
            "zero. The lines of 43, 44 and 45 u lie close together and end near 8.7 microseconds, the line of 58 u is steeper and "
            "ends at 10.0. A dashed horizontal line at 6 microseconds cuts the light ions further to the right. Right: the end of "
            "the track enlarged, with 8.62, 8.72 and 8.82 microseconds for 43, 44 and 45 u.")
def race(c):
    page(c, FULL, 3.3)
    x0, y0, w, h, top = 1.25, 1.2, 6.6, 6.6, 11.0
    at = lambda d, t: (x0 + w * d, y0 + h * t / top)
    c.segment(at(0, 0), at(1.04, 0), color="ink", width=0.8)
    c.segment(at(0, 0), at(0, top), color="ink", width=0.8)
    for d in (0, 0.25, 0.5, 0.75, 1):
        c.tick(at(d, 0), (0, 1), length=5)
        c.text((at(d, 0)[0], y0 - 0.36), STRUT + f"{d:g}", color="mutedtext")
    for t in range(0, 11, 2):
        c.tick(at(0, t), (1, 0), length=5)
        c.text((x0 - 0.32, at(0, t)[1]), STRUT + str(t), color="mutedtext")
    c.text((x0 + w / 2, 0.38), STRUT + "distance in m")
    c.text((x0 - 0.9, y0 + h + 0.3), STRUT + r"time in \textmu s", pos="right", gap=0)
    c.segment(at(0, 6), at(1.02, 6), color=GREY, width=1.0, dash="dashed")
    for m, name, dash in IONS:
        c.segment(at(0, 0), at(1, flight(m)), color=MASS if m != 58 else "ink", width=1.3, dash=dash)
        d = 6 / flight(m)
        c.circle(at(d, 6), 0.07, n=24, color=MASS if m != 58 else "ink", fill="white", width=1.2)
    c.text(at(0.86, 9.95), STRUT + "58 u")
    c.text((at(0.12, 6)[0], at(0, 6)[1] + 0.28), STRUT + r"6 \textmu s", color="mutedtext")
    a, b, u, v = 9.1, 1.2, 4.1, 6.6
    c.rounded_rect(a - 0.05, b, a + u, b + v, 0.12, color=GREY, width=0.8, fill="white")
    c.rounded_rect(at(0.955, 0)[0], at(0, 8.3)[1], at(1.03, 0)[0], at(0, 9.15)[1], 0.05, color=GREY, width=0.8)
    c.segment((at(1.03, 0)[0], at(0, 9.15)[1]), (a, b + v - 0.1), color=GREY, width=0.6)
    c.segment((at(1.03, 0)[0], at(0, 8.3)[1]), (a, b + 0.1), color=GREY, width=0.6)
    lo, hi, da = 8.45, 8.95, 0.97
    zoom = lambda d, t: (a + 0.1 + (d - da) / (1 - da) * 2.0, b + (t - lo) / (hi - lo) * v)
    c.segment((zoom(1, lo)[0], b), (zoom(1, lo)[0], b + v), color=GREY, width=0.8)
    for m, name, dash in IONS[:3]:
        t = flight(m)
        d = max(da, lo / t)
        c.segment(zoom(d, d * t), zoom(1, t), color=MASS, width=1.6, dash=dash)
        c.circle(zoom(1, t), 0.08, n=24, color=MASS, fill="white", width=1.4)
        c.text((zoom(1, t)[0] + 0.15, zoom(1, t)[1]), STRUT + f"{name}, {t:.2f}", pos="right", gap=0, color=MASS)
    c.text((a + u / 2, 0.38), STRUT + "the last three centimetres")
