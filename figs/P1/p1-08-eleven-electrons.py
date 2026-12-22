"""P1, Chapter 8, fig:pul-eleven-electrons. The eleven ionization energies of sodium on a log axis."""

import math

from _p1_08 import LEFT, PULL, PUSH
from _p1_08_price import LADDER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NA = LADDER["Na"]
assert round(NA[1] / NA[0], 1) == 9.2 and round(NA[9] / NA[8], 1) == 4.9


@figure("p1-08-eleven-electrons", size=(FULL, 2.9), kind="graph",
        alt="The energy to take each of the eleven electrons of sodium, one after the other, on a log axis. The first costs 5 "
            "electronvolts. Then comes a jump to 47, and eight prices that climb slowly to 300. A second jump leads to 1465 "
            "and 1649 for the last two.")
def eleven(c):
    f = ph.Frame(c, (0, 11.6), (0.4, 3.5), box=(0, 0, 10.4, 4.8))
    f.axes(r"\text{electron taken}", r"\text{price}", "", "eV", xticks=range(1, 12), yticks=(1, 2, 3), grid=False,
           yticklabels=["10", "100", "1000"])
    for a, b, colour, words, at in ((0, 1, PULL, "3s", (1.0, 1.02)), (1, 9, LEFT, "2s and 2p", (6.0, 1.72)),
                                    (9, 11, PUSH, "1s", (10.5, 2.82))):
        xs = list(range(a + 1, b + 1))
        ys = [math.log10(e) for e in NA[a:b]]
        if b - a > 1:
            f.curve((xs, ys), color=colour, width=1.2)
        for x, y in zip(xs, ys, strict=True):
            c.point(f(x, y), color=colour, r=2.6)
        c.text(f(*at), words, color=colour)
    for a in (1, 9):
        c.path([f(a, math.log10(NA[a - 1])), f(a + 1, math.log10(NA[a]))], color="muted", width=0.8, dash="dashed")
    c.text(f(2.0, 1.2), "9 times", pos="right")
    c.text(f(9.35, 2.95), "5 times", pos="left")
