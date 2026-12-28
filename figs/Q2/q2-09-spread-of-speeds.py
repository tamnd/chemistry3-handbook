"""Q2, Chapter 9, fig:spr-speeds. The speeds of the balls in the quiet run beside the curve of Maxwell."""

from _q2_09 import FIELD, FULL, MARK, MASS, MEASURED, R, argon, exp, graph, page, pi, rect, through, words

from chb.figlib import figure


@figure("q2-09-spread-of-speeds", size=(FULL, 2.6), kind="graph",
        alt="Bars for the speeds of the balls in forty moments of the quiet run, in steps of 50 metres per second. The highest bar is at 150 to 200. "
            "A black curve, the rule of Maxwell for 86.4 kelvin, goes through the tops of the bars.")
def fig(c):
    page(c, FULL, 2.6)
    s = [(r["from_m_s"], r["balls_in_40_moments_of_the_quiet_run"]) for r in argon("speeds")]
    n = sum(b for _, b in s)
    assert n == 40 * 108
    a = MASS / (R * 86.4) * 1e-6
    def share(v):
        return 4 * pi * (a / (2 * pi)) ** 1.5 * v * v * exp(-a * v * v / 2) * 50 * 100
    assert abs(sum(share(25 + 50 * i) for i in range(24)) - 100) < 0.1
    f = graph(c, (1.3, 1.5, 9.6, 5.5), (0, 650), (0, 25), (0, 100, 200, 300, 400, 500, 600), (0, 10, 20), "speed / (m/s)", "share of the balls / \\%")
    for v, b in s[:12]:
        if b:
            rect(c, *f(v + 2, 0), *f(v + 48, 100 * b / n), color=FIELD, fill=FIELD, k=0.6)
    through(c, f, [(5 * i, share(5 * i)) for i in range(131)], color=MEASURED, width=1.8, layer=MARK)
    rect(c, 10.0, 4.6, 10.5, 4.95, color=FIELD, fill=FIELD, k=0.6)
    words(c, 10.7, 4.78, "our run", pos="right")
    c.segment((10.0, 3.9), (10.5, 3.9), color=MEASURED, width=1.8)
    words(c, 10.7, 3.9, "Maxwell, 86.4 K", pos="right")
