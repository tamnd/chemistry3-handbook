"""P7, Chapter 5, fig:nst-then-the-points. The measured voltages over the three theories, and what is left."""

import math

from _p7 import GREY, measured, page, tint
from _p7_05 import PAGE, ROWS, graph, say, volts

from chb.figlib import BACK, FULL, MARK, figure

TICKS = (0.001, 0.01, 0.1)
LEFT = {a: [volts(m, a) - PAGE[m, 25] for m in ROWS] for a in (None, 0, 0.5)}
assert [round(LEFT[a][-1], 2) for a in (None, 0, 0.5)] == [-11.67, 7.41, 0.89]


@figure("p7-05-then-the-points", size=(FULL, 3.55), kind="graph",
        alt="Top: eight measured dots on the three falling curves. Bottom: prediction minus measurement in millivolts. Without a cloud it falls from -1.8 to -11.7. With the limiting "
            "law it rises from 0.1 to 7.4. With a size of 0.50 nanometres it stays in the grey band from -1 to 1.")
def points(c):
    page(c, FULL, 3.55)
    x0, xt, xl = math.log10(0.0007), [math.log10(t) for t in TICKS], [f"{t:g}" for t in TICKS]
    f = graph(c, (x0, -0.9), (0.3, 0.62), (1.5, 5.6, 10.7, 8.1), xt, (0.3, 0.4, 0.5, 0.6), "", "voltage, V", xl=["", "", ""])
    g = graph(c, (x0, -0.9), (-13, 9), (1.5, 1.25, 10.7, 4.4), xt, (-10, -5, 0, 5), "molality, mol/kg", "prediction minus measurement, mV", xl=xl)
    c.path([g(x0, -1), g(-0.9, -1), g(-0.9, 1), g(x0, 1)], closed=True, color=None, fill=tint(GREY, 0.75), layer=BACK)
    for a, words, dash, dx in ((0, "limiting law", "dashed", 0), (0.5, "size 0.50 nm", "solid", 0), (None, "no cloud", "dash dot", 0)):
        ink = "accent" if a == 0.5 else "ink"
        f.curve(lambda x, a=a: volts(10**x, a) / 1000, dash=dash, width=1.0, color=ink)
        g.curve(([math.log10(m) for m in ROWS], LEFT[a]), dash=dash, width=1.0, color=ink)
        for m, v in zip(ROWS, LEFT[a], strict=True):
            c.circle(g(math.log10(m), v), 0.06, color=ink, fill=ink, layer=MARK)
        say(c, g(-1 + dx, LEFT[a][-1]), words, gap=9, color=ink)
    measured(c, [f(math.log10(m), PAGE[m, 25] / 1000) for m in ROWS])
    say(c, f(-1.9, 0.5), "dots: measured", gap=0)
