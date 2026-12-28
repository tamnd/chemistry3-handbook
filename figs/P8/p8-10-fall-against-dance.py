"""P8, Chapter 10, fig:stl-fall-against-dance. The fall and the dance of a grain against its size."""

from _p8_10 import BLUE, RED, STRUT, Paper, dot, equal, fall, page, says, way

from chb.figlib import figure


@figure("p8-10-fall-against-dance", size=(5.3, 3.3), kind="graph", aspect="auto",
     alt="On paper with steps of ten the way by falling rises steeply with the size, and the way by dancing falls slowly. For one second the lines cross at 1 µm. For one hour, drawn dashed, both lie higher and cross at 0.19 µm.")
def fall_against_dance(c):
    page(c, 5.3, 3.3)
    p = Paper(c, (1.9, 11.6), (1.5, 7.3), (1e-8, 1e-5), (1e-4, 1e5), xlog=True, ylog=True)
    p.bottom([1e-8, 1e-7, 1e-6, 1e-5], "diameter", ["10 nm", "100 nm", "1 µm", "10 µm"], grid=True)
    p.left([1e-4, 1e-2, 1, 100, 1e4], "way", ["0.1 nm", "10 nm", "1 µm", "0.1 mm", "1 cm"], grid=True)
    for t, dash, n in ((1, "solid", "1 s"), (3600, "dashed", "1 h")):
        p.curve(lambda d, t=t: fall(d) * t * 1e6, 1e-8, 1e-5, color=RED, width=2.0, dash=dash)
        p.curve(lambda d, t=t: way(d, t) * 1e6, 1e-8, 1e-5, color=BLUE, width=2.0, dash=dash)
        e = equal(t)
        q = p.at(e, way(e, t) * 1e6)
        dot(c, q, "ring", "ink", 0.12)
        a = p.at(1e-5, way(1e-5, t) * 1e6)
        c.text((a[0] + 0.1, a[1]), STRUT + "dance, " + n, pos="right", color=BLUE, gap=0)
    a = p.at(1e-5, fall(1e-5) * 1e6)
    c.text((a[0] + 0.1, a[1]), STRUT + "fall, 1 s", pos="right", color=RED, gap=0)
    a = p.at(4.5e-6, fall(4.5e-6) * 3600 * 1e6)
    c.text((a[0] - 0.15, a[1] + 0.15), STRUT + "fall, 1 h", pos="left", color=RED, gap=0)
    says(c, 13.2, 7.95, "computed for quartz")
