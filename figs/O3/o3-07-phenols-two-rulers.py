"""O3, Chapter 7, fig:ham-phenols. The acid strength of nine phenols, the line of the six without a para guest, and what two guests need."""

import numpy as np
from _o3_07 import FULL, META, MINUS, PARA, PHENOLS, POINT, dot, figure, fit, graph, line, name, page, say, sigma

ROWS = [(p, g, sigma(p, g), PHENOLS["", "H"] - v) for (p, g), v in PHENOLS.items()]
B, _, A, R2 = fit([(s, v) for p, _, s, v in ROWS if p != "p"])
assert round(B, 2) == 2.31 and round(R2, 3) == 0.997
for guest, need in (("CN", 0.88), ("NO2", 1.23)):
    assert abs((next(v for p, g, _, v in ROWS if (p, g) == ("p", guest)) - A) / B - need) < 0.02


@figure("o3-07-phenols-two-rulers", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A graph of the logarithm of K over K0 against sigma for nine phenols. A line with the slope 2.31 goes through phenol and five "
            "meta guests, and para Cl is close to it. Para CN at 0.62 and 2.03 and para NO2 at 0.78 and 2.84 stand above the line. Dashed "
            "arrows go from them to the right, to the line at 0.88 and at 1.23.")
def phenols(c):
    page(c, FULL, 3.2)
    f = graph(c, (1.3, 1.15, 13.0, 7.3), (-0.1, 1.35), (-0.3, 3.2), r"$\sigma$, and $\sigma^-$ at the end of the arrows", r"$\lg(K/K_0)$",
              [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], [0, 1, 2, 3], yd=0)
    line(c, f, B, A, -0.06, 0.74)
    line(c, f, B, A, 0.74, 1.33, dash="dashed")
    where = {("m", "NO2"): "right", ("m", "CN"): "right", ("m", "Cl"): "below", ("m", "Br"): "right", ("p", "Cl"): "above left"}
    for p, g, s, v in ROWS:
        if (p, g) in (("p", "CN"), ("p", "NO2")):
            q = (v - A) / B
            c.arrow(tuple(f(s + 0.015, v)), tuple(f(q - 0.008, v)), color=PARA, width=0.9, dash="dashed")
            c.segment(tuple(f(q, v)), tuple(f(q, -0.3)), color=PARA, width=0.6, dash="dotted")
            say(c, *(np.array(f(q, -0.1)) + (0.1, 0.05)), f"${MINUS[g]:.2f}$", PARA, "right")
        dot(c, f, s, v, name(p, g), "left" if g in ("CN", "NO2") and p == "p" else where.get((p, g), "below right"),
            PARA if p == "p" else META if p else POINT, gap=5)
