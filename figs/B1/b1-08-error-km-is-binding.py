"""B1, Chapter 8, fig:mmk-same-km. Two invented enzymes with the same K_M; one of them holds its substrate a hundred times more firmly."""

from _b1 import page
from _b1_08 import law, line, sample, say
from chb.figlib import FULL, figure

ONE, TWO = (1e7, 1000.0, 10.0), (1e7, 10.0, 1000.0)       # k_1 in L/(mol s), k_-1 and k_cat in 1/s; invented
INK = ("#DB2777", "#1E3A5F")


@figure("b1-08-error-km-is-binding", size=(FULL, 2.8), kind="graph",
        alt="Two graphs against the substrate from 0 to 0.5 millimoles per litre. Left, the rates of enzyme 1 and enzyme 2 lie on one curve. Right, the share of pockets that would be full by holding only: enzyme 2 is "
            "nearly full at once, enzyme 1 fills slowly.")
def draw(c):
    page(c, FULL, 2.8)
    km = [1000 * (b + cat) / a for a, b, cat in (ONE, TWO)]
    hold = [1000 * b / a for a, b, cat in (ONE, TWO)]     # mmol/L
    assert abs(km[0] - 0.101) < 1e-9 and abs(km[1] - 0.101) < 1e-9 and abs(hold[0] / hold[1] - 100) < 1e-9
    for k, (words, values) in enumerate((("rate, in percent of the highest", km), ("full pockets, if it only held", hold))):
        x, y, w, h = 1.2 + 6.65 * k, 1.95, 4.95, 3.85

        def at(p, q, x=x, y=y, w=w, h=h):
            return x + w * p / 0.5, y + h * q
        for v in (0, 0.5, 1):
            c.segment(at(0, v), at(0.5, v), color="light", width=0.7)
            say(c, at(0, v), rf"{100 * v:.0f}\%", "left")
        for v in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
            say(c, at(v, 0), f"{v:g}", "below")
        c.path([(x, y + h + 0.1), (x, y), (x + w, y)], width=1.0)
        line(c, at, lambda s, v=values: law(s, v[0]), 0, 0.5, INK[0], 4.4 if k == 0 else 2.2, power=2)
        line(c, at, lambda s, v=values: law(s, v[1]), 0, 0.5, "#93C5FD" if k == 0 else INK[1], 1.4 if k == 0 else 2.2, "dashed", n=300, power=3)
        say(c, (x, y + h + 0.45), words, "right", "mutedtext", gap=0)
        say(c, (x + w / 2, 1.15), "substrate in mmol/L", "center", "mutedtext")
    sample(c, 3.4, 0.4, INK[0], "enzyme 1", width=2.2)
    sample(c, 7.6, 0.4, INK[1], "enzyme 2", "dashed", width=2.2)
