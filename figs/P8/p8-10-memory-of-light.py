"""P8, Chapter 10, fig:stl-memory. How three crowds of grains forget."""

import math

from _p8_10 import BLUE, GRAIN, STRUT, TEAL, Paper, dot, flicker, page, says

from chb.figlib import figure


@figure("p8-10-memory-of-light", size=(5.3, 3.0), kind="graph", aspect="auto",
     alt="Three curves of one shape on a time scale with steps of ten. Each begins at 1 and falls to 0. The curve for 10 nm falls near 0.03 ms, the one for 100 nm near 0.3 ms, and the one for 1000 nm near 3 ms.")
def memory_of_light(c):
    page(c, 5.3, 3.0)
    p = Paper(c, (1.8, 12.9), (1.5, 6.5), (1e-6, 0.1), (0, 1.08), xlog=True)
    p.bottom([1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 0.1], "time", ["0.001 ms", "0.01 ms", "0.1 ms", "1 ms", "10 ms", "100 ms"], grid=True)
    p.left([0, 0.5, 1], "likeness of the light", grid=True)
    a, b = p.at(1e-6, math.exp(-1)), p.at(0.1, math.exp(-1))
    c.segment(a, b, color="muted", width=0.9, dash="dashed")
    c.text((a[0] - 0.12, a[1]), STRUT + "1/e", pos="left", color="mutedtext", gap=0, size="small")
    for d, n, col, dash in ((1e-8, "10 nm", BLUE, "solid"), (1e-7, "100 nm", TEAL, "dashed"), (1e-6, "1000 nm", GRAIN, "dash dot")):
        f = flicker(d)
        p.curve(lambda t, f=f: math.exp(-2 * t / f), 1e-6, 0.1, n=160, color=col, width=2.0, dash=dash)
        q = p.at(f / 2, math.exp(-1))
        dot(c, q, "ring", col, 0.1)
        c.text((p.at(f * 0.24, 1)[0] + 0.15, p.at(1, 0.68)[1]), STRUT + n, pos="right", color=col, gap=0)
    says(c, 13.2, 7.2, "computed for red laser light, 90°")
