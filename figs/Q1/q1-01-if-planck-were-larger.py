"""Q1, Chapter 1, fig:col-if-planck. The still picture of the moving figure: the constant of Planck half as large again."""

from _q1 import GREY, PLUS, STRUT, TOTAL, page, tint
from _q1_01 import A0, RY, graph, total

from chb.figlib import FULL, figure

H = 1.5
assert round(A0 * H * H, 1) == 119.1 and round(RY / H / H, 2) == 6.05


@figure("q1-01-if-planck-were-larger", size=(FULL, 2.7), kind="graph", aspect="auto",
        alt="Left, two round atoms: ours with a radius of 53 picometres, and one with 119 picometres for a constant of Planck that is "
            "1.5 times as large. Right, the two curves of the sum. The new lowest place is farther out and higher, at minus 6.0 "
            "electronvolts.")
def if_planck(c):
    page(c, FULL, 2.7)
    q, unit = (2.6, 3.7), 0.0175
    c.circle(q, unit * A0 * H * H, color=PLUS, width=1.4, fill=tint(PLUS, 0.88))
    c.circle(q, unit * A0, color=GREY, width=1.0, dash="dashed", fill="white")
    c.circle(q, 0.07, color=None, fill=TOTAL)
    c.text((2.6, 3.7 - unit * A0), "ours", pos="above", gap=3, size="footnotesize", color=GREY)
    c.text((2.6, 0.95), STRUT + "$\\hbar$ 1.5 times as large", pos="center")
    c.text((2.6, 0.4), STRUT + "119 pm, −6.0 eV", pos="center", color=PLUS)
    f = graph(c, (0, 300), (-16, 8), (6.7, 1.25, 13.0, 5.8), (0, 100, 200, 300), (-15, -10, -5, 0, 5), "$r$ in pm", "sum in eV", zero=True)
    for h, colour, dash, w in ((1.0, GREY, "dashed", 1.2), (H, PLUS, "solid", 1.9)):
        k = h * h
        lo = next(r / 10 for r in range(100, 3000) if total(r / 10, c=k) < 8)
        f.curve(lambda r, k=k: total(r, c=k), lo, 300, color=colour, width=w, dash=dash)
        c.points([f(A0 * k, -RY / k)], color=colour, r=2.8)
