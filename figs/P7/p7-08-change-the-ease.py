"""P7, Chapter 8, fig:wal-change-the-ease. The voltage of the cell against the ease of sodium."""

import math

from _p7 import CATION, STRUT, page, tint
from _p7_08 import MARK, balance, goldman, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

E_K, E_NA = balance(4, 100), balance(145, 12)
SEEN = [(p, goldman((1, p, 0))) for p in (0.01, 1, 20)]
assert [round(v, 1) for _, v in SEEN] == [-77.8, 7.6, 57.3] and (round(E_K, 1), round(E_NA, 1)) == (-86.0, 66.6)


@figure("p7-08-change-the-ease", size=(FULL, 3.0), kind="graph",
        alt="The voltage in millivolts against the ease of sodium divided by that of potassium, from 0.0001 to 10,000. An S-shaped curve goes from the balance of "
            "potassium at minus 86 up to the balance of sodium at plus 67. Three points: minus 77.8 at 0.01, plus 7.6 at 1 and plus 57.3 at 20.")
def ease(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (-4, 4), (-100, 80), box=(1.5, 1.3, 12.8, 6.4))
    c.path([f(-4, E_K), f(4, E_K), f(4, E_NA), f(-4, E_NA)], closed=True, color=None, fill=tint(CATION, 0.93))
    f.axes("", "", "", "", xticks=(-4, -2, 0, 2, 4), xticklabels=("0.0001", "0.01", "1", "100", "10,000"), yticks=(-100, -50, 0, 50), xat=-100, over=0.12)
    names(c, f, "ease of sodium divided by ease of potassium", "inside minus outside, mV", down=0.85, up=0.2)
    for v, words, x, pos in ((E_K, "potassium at rest", 4, "above"), (E_NA, "sodium at rest", -4, "below")):
        c.segment(f(-4, v), f(4, v), color=CATION, width=1.2, dash="dashed")
        p = f(x, v)
        c.text((p[0] - 1.6 if x > 0 else p[0] + 1.4, p[1]), STRUT + words, pos=pos, gap=1, color=CATION)
    xs = [-4 + 0.04 * k for k in range(201)]
    f.curve((xs, [goldman((1, 10**x, 0)) for x in xs]), color="accent", width=2.4)
    for p, v in SEEN:
        c.circle(f(math.log10(p), v), 0.1, color="ink", width=0.6, fill="ink", layer=MARK)
        c.text(f(math.log10(p), v), f"${v:+.1f}$", pos=140 if v < -50 else -25, gap=6)
