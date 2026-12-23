"""P3, Chapter 12, fig:ext-half-equation. One mixture, three equations, three constants."""

import math

from _p3_12 import GIBBS, constant, grid, minus, page, shift, words

from chb.figlib import FULL, figure

COLOURS = "real"
G = shift(1000)
ROWS = []
for _m, _eq in ((1, "$\\mathrm{CO + H_2O \\rightleftharpoons CO_2 + H_2}$"),
                (0.5, "$\\mathrm{\\tfrac{1}{2}CO + \\tfrac{1}{2}H_2O \\rightleftharpoons \\tfrac{1}{2}CO_2 + \\tfrac{1}{2}H_2}$"),
                (2, "$\\mathrm{2CO + 2H_2O \\rightleftharpoons 2CO_2 + 2H_2}$")):
    ROWS.append((_eq, minus(_m * G, 2), f"{constant(_m * G, 1000):.2f}", ("$K$", "$\\sqrt{K}$", "$K^2$")[len(ROWS)]))
assert [r[2] for r in ROWS] == ["1.44", "1.20", "2.07"] and math.isclose(constant(G / 2, 1000) ** 2, constant(G, 1000))


@figure("p3-12-half-equation-half-power", size=(FULL, 1.95), kind="drawing",
        alt="A table with three equations for one reaction at 1000 K. As usual: minus 3.02 kJ/mol and a constant of 1.44. With halves: "
            "minus 1.51 and 1.20, the square root. Doubled: minus 6.04 and 2.07, the square. A bracket beside all rows says that 54.5 percent "
            "reacts in each case.")
def half(c):
    page(c, FULL, 1.95)
    ys = grid(c, 0.3, 4.5, (5.6, 2.1, 1.3, 1.1), ROWS, head=("the equation", "$\\Delta G^\\circ$, kJ/mol", "constant", ""), row=0.92,
              colours={1: GIBBS})
    c.path([(10.55, ys[0] + 0.4), (10.7, ys[0] + 0.4), (10.7, ys[-1] - 0.4), (10.55, ys[-1] - 0.4)], color="muted", width=0.9)
    words(c, (10.8, ys[1] + 0.24), "one mixture:", pos="right", gap=1)
    words(c, (10.8, ys[1] - 0.24), "54.5 \\% react", pos="right", gap=1)
