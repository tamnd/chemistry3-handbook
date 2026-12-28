"""Q2, Chapter 9, fig:spr-shakes. The temperature of the quiet run of 108 balls over twenty picoseconds."""

from _q2_09 import BACK, FIELD, FULL, argon, graph, page, sqrt, through, tint, words

from chb.figlib import figure


@figure("q2-09-temperature-shakes", size=(FULL, 2.6), kind="graph",
        alt="The temperature of the box from 0 to 20 picoseconds. It jumps up and down between about 72 and 100 kelvin. A dashed line shows the mean, "
            "86.4 kelvin, and a band of 4.6 kelvin on each side.")
def fig(c):
    page(c, FULL, 2.6)
    q = [(r["time_ps"], r["temperature_seed_1_K"]) for r in argon("quiet")]
    m = sum(v for _, v in q) / len(q)
    s = sqrt(sum((v - m) ** 2 for _, v in q) / len(q))
    assert (round(m, 1), round(s, 1)) == (86.4, 4.6) or (round(m, 1), round(s, 2)) == (86.4, 4.55), (m, s, min(q, key=lambda t: t[1]), max(q, key=lambda t: t[1]))
    f = graph(c, (1.4, 1.5, 10.0, 5.5), (0, 20), (60, 110), (0, 5, 10, 15, 20), (60, 70, 80, 90, 100, 110), "time / ps", "temperature / K")
    c.path([f(0, m - s), f(20, m - s), f(20, m + s), f(0, m + s)], closed=True, color=None, fill=tint(FIELD, 0.86), layer=BACK)
    through(c, f, q, width=1.0)
    c.path([f(0, m), f(20, m)], color="ink", width=1.3, dash="dashed")
    words(c, 10.3, f(0, m)[1], "mean 86.4 K", pos="right")
    words(c, 10.3, f(0, m)[1] - 0.6, "spread 4.6 K", pos="right", color=FIELD)
