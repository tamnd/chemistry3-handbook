"""F2, Chapter 7, fig:cry-lab-balance. The mass balance of the home lab on a line of percent, with what two scales know of it."""

import math

from _f2_05 import GOOD
from _f2_07 import PUSH, STEEL, WATER, tint

from chb.figlib import FULL, figure

IN, OUT = 32.0, 19.8 + 9.6 + 2.0                           # g, the invented result of ex:cry-close-the-balance
B = 100 * OUT / IN


def unsure(step):
    """The standard uncertainty of the balance in percent: three masses on each side, each of them from two readings."""
    one = math.sqrt(3) * step / math.sqrt(6)
    return B * math.hypot(one / OUT, one / IN)


assert abs(B - 98.125) < 1e-9 and 3.0 < unsure(1.0) < 3.2 and 0.030 < unsure(0.01) < 0.032


@figure("f2-07-lab-read-your-balance", size=(FULL, 2.0), kind="graph", aspect="auto",
        alt="A line from 92 to 106 percent in three zones. Below 97: something is lost. From 97 to 101: closed. Above 101: something is wet. A dot stands at 98.1. Under it a long bar for a scale with "
            "steps of 1 gram, from 95 to 101 percent, and a tiny one for steps of 0.01 gram.")
def balance(c):
    lo, hi = 92, 106
    for a, b, words, colour in ((lo, 97, "something is lost", WATER), (97, 101, "closed", GOOD), (101, hi, "something is wet", PUSH)):
        c.polygon([(a, 0.25), (b, 0.25), (b, 1.35), (a, 1.35)], fill=tint(colour, 0.78), color=None)
        c.text(((a + b) / 2, 1.08), words, gap=0, size="small")
    c.number_line(lo, hi, 1, every=1, arrows="")
    c.text((hi + 0.45, 0), "\\%", pos="right", gap=3)
    c.point((B, 0.5), color="ink", r=4)
    for y, step, words in ((-1.15, 1.0, "steps of 1 g"), (-1.75, 0.01, "steps of 0.01 g")):
        u = unsure(step)
        c.segment((B - u, y), (B + u, y), color=STEEL, width=4.0)
        c.text((B - max(u, 0.1) - 0.1, y), words, pos="left", gap=3, size="small")
    c.segment((B, 0.35), (B, -1.95), color="muted", width=0.7, dash="dashed")
