"""S14, Chapter 4, fig:shr-shorter-and-dearer. The price of three bonds between carbon atoms against their length."""

import numpy as np
from _s14_04 import MARK, PRICE
from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LENGTH = {"C-C": 153.6, "C=C": 133.9, "C#C": 120.3}          # pm, data/P1/bond-lengths-18
assert [round(PRICE[b], 2) for b in LENGTH] == [3.43, 6.11, 8.40]


@figure("s14-04-shorter-and-dearer", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph with the length from 110 to 160 pm along the bottom and the price from 0 to 10 eV upward. Three points on a bent line: "
            "the single bond at 154 pm and 3.4 eV, the double bond at 134 pm and 6.1 eV, the triple bond at 120 pm and 8.4 eV.")
def dearer(c):
    f = ph.Frame(c, (110, 160), (0, 10), box=(0, 0, 8.6, 5.0))
    f.axes("", "", xticks=range(110, 161, 10), yticks=range(0, 11, 2))
    xs, ys = list(LENGTH.values()), [PRICE[b] for b in LENGTH]
    bow = np.polyfit(xs, ys, 2)
    f.curve(lambda x: np.polyval(bow, x), 120.3, 153.6, color=MARK, width=1.2, dash="dashed")
    for (b, x), t in zip(LENGTH.items(), ("C-C, one pair", "C=C, two pairs", r"C$\equiv$C, three pairs"), strict=True):
        c.point(f(x, PRICE[b]), r=2.6, color=MARK)
        c.label(f(x, PRICE[b]) + (0.18, 0.22), t, pos="right" if x < 150 else "above", math=False, size="footnotesize")
    c.label((8.6, -0.85), "length in pm", pos="left", math=False, size="footnotesize")
    c.label((0, 5.4), "average price in eV", pos="right", math=False, size="footnotesize", gap=5)
