"""P2, Chapter 8, fig:pro-cubic-root. One rising side, one falling side, one crossing. The moving twin is
interactive/cubic-root."""

import math

from _p2_08 import ACID, BASE, KA, KW, ph, weak_h

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

CASES = ((0.83, "vinegar, 0.83 mol/L"), (1.0e-5, "0.000010 mol/L"))


def minus(h, conc):
    """The charge of the negative ions in mol/L at a trial value h."""
    return KW / h + conc * KA / (h + KA)


@figure("p2-08-cubic-root", size=(FULL, 2.75), panels=2, aspect="auto", share=False, kind="graph",
        alt="Two graphs with the pH from 0 to 14 below and the charge in powers of ten at the side. In both the line of "
            "the plus charges falls from left to right and the curve of the minus charges rises, first along a flat "
            "step. They cross once: at pH 2.42 for vinegar, and at pH 5.15 for the very dilute acid.")
def cubic_root(a, b):
    for c, (conc, words) in zip((a, b), CASES, strict=True):
        t = (-12, -8, -4, 0)
        pl.plot_frame(c, 0, 14, -14, 0, x="\\mathrm{pH}", y="\\text{charge}" if c is a else "", yunit="mol/L" if c is a else "",
                      xticks=(0, 2, 4, 6, 8, 10, 12, 14), yticks=t, yticklabels=[f"10^{{{n}}}" if n else "1" for n in t])
        c.segment((0, 0), (14, -14), color=ACID, width=1.5)
        pts = [(x / 20, math.log10(minus(10 ** (-x / 20), conc))) for x in range(281)]
        c.curve([p for p in pts if p[1] <= 0.03], color=BASE, width=1.5)
        x = ph(weak_h(conc))
        c.segment((x, -14), (x, -x), color="muted", width=0.7, dash="dashed")
        c.point((x, -x), color="ink", r=3)
        c.text((x + 0.3, -13.1), f"{x:.2f}", pos="right", tick=True)
        c.caption = words
    a.text((8.6, -8.4), "plus", pos="below left", color=ACID, gap=1)
    a.text((10, -0.35), "minus", pos="below", color=BASE, gap=0)
    b.text((8.6, -8.4), "plus", pos="below left", color=ACID, gap=1)
    b.text((7.6, -4.7), "minus", pos="above", color=BASE, gap=0)
