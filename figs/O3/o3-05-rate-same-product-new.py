"""O3, Chapter 5, fig:hid-rate-same-product-new. The rate stays, and the product changes."""

from _o3 import GREY, OUT, STRUT
from _o3_05 import HALF, INKS, graph, left, page

from chb.figlib import FULL, figure


@figure("o3-05-rate-same-product-new", size=(FULL, 2.3), kind="graph",
        alt="Two lines against the chloride concentration from 0 to 0.050 mol per litre. The rate stays level at 100 percent. The share of the product with chloride rises from 0 over 50 percent at 0.0076 to 87 percent.")
def views(c):
    page(c, FULL, 2.3)
    half = HALF["two p-methoxy"]
    f = graph(c, (1.5, 1.35, 9.4, 4.8), (0, 0.050), (0, 110), r"$[\mathrm{Cl}^{-}]$, mol/L", "percent", (0, 0.01, 0.02, 0.03, 0.04, 0.05), (0, 25, 50, 75, 100),
              ["0", "0.01", "0.02", "0.03", "0.04", "0.05"])
    f.curve(([0, 0.05], [100, 100]), color=INKS[1], width=1.6)
    f.curve(lambda x: 100 * (1 - left(x, half)), 0, 0.05, color=OUT, width=1.6, dash="dashed")
    c.segment(tuple(f(half, 0)), tuple(f(half, 50)), color=GREY, width=0.8, dash="dotted")
    c.circle(tuple(f(half, 50)), 0.08, fill="white", color=OUT, width=1.0)
    c.text((f(half, 0)[0] + 0.15, f(0, 14)[1]), STRUT + "half at 0.0076 mol/L", pos="right", gap=0)
    top, end = f(0, 100)[1], f(0, 100 * (1 - left(0.05, half)))[1]
    c.text((9.7, top + 0.12), STRUT + "speed of the bromide", pos="right", gap=0, color=INKS[1])
    c.text((9.7, end - 0.35), STRUT + "share of the product", pos="right", gap=0, color=OUT)
    c.text((9.7, end - 0.78), STRUT + "that carries chloride", pos="right", gap=0, color=OUT)
    assert round(100 * (1 - left(0.05, half))) == 87
