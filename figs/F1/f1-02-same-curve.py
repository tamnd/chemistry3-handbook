"""F1, Chapter 2, fig:lgs-same-curve. One decay with three marks: a half, one part in e, and a tenth."""

import math

from _f1_02 import BLUE, GREEN, RED, VIOLET, lg

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K = math.log(10) / 10                                  # 1/h, a tenth is left after 10 h


@figure("f1-02-same-curve", size=(FULL, 2.9), kind="graph",
        alt="A falling curve from 1 at the start to 0.1 at 10 hours. Three points are marked: one half at 3.01 hours, 0.37 at 4.34 hours and "
            "0.1 at 10 hours. Each point has the form of the curve with the base one half, e or ten.")
def same_curve(c):
    f = ph.Frame(c, (0, 12), (0, 1), box=(0, 0, 18.5, 9.6))
    f.axes("t", "", r"\mathrm{h}", "", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.3)
    c.text((0.3, 9.9), "share that is left", pos="right", gap=0)
    c.curve(f.fn(lambda t: math.exp(-K * t), 0, 12, n=200), color=GREEN, width=1.9)
    rows = ((10 * lg(2), 0.5, RED, r"\left(\frac{1}{2}\right)^{t/3.01\,\mathrm{h}}"), (1 / K, 1 / math.e, VIOLET, r"\mathrm{e}^{-0.2303\,t/\mathrm{h}}"),
            (10, 0.1, BLUE, r"10^{-t/10\,\mathrm{h}}"))
    for t, y, colour, words in rows:
        assert abs(math.exp(-K * t) - y) < 1e-12 and abs(0.5 ** (t / (10 * lg(2))) - y) < 1e-12
        c.path([f(0, y), f(t, y), f(t, 0)], color=colour, width=0.8, dash="dashed")
        c.points([f(t, y)], color=colour, r=3)
        c.label(f(t, y), words, pos="above right", gap=7, color=colour)
    assert round(10 * lg(2), 2) == 3.01 and round(1 / K, 2) == 4.34 and round(K, 4) == 0.2303
