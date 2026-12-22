"""P2, Chapter 8, fig:pro-kw-hyperbola. The two ions of water: one product, on normal and on logarithmic axes."""

import math

from _p2_08 import ACID, BASE, KW

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

LINE = "accent"


@figure("p2-08-kw-hyperbola", size=(FULL, 2.7), panels=2, aspect="auto", share=False, kind="graph",
        alt="Two graphs of the concentration of OH- against that of H3O+. Left, with normal axes up to 5 times ten to "
            "the minus 7: a curve that comes down steeply and flattens, through the point 1, 1 of pure water. Right, "
            "with axes in powers of ten from ten to the minus 14 to 1: a straight falling line, with pure water in "
            "the middle, a solution of hydrochloric acid at the lower right and lime water at the upper left.")
def kw_hyperbola(a, b):
    k = KW * 1e14
    pl.plot_frame(a, 0, 5, 0, 5, x=r"10^7\,[\mathrm{H_3O^+}]", y=r"10^7\,[\mathrm{OH^-}]", xunit="mol/L", yunit="mol/L",
                  xticks=range(6), yticks=range(6))
    a.curve([(x / 100, k / (x / 100)) for x in range(20, 501, 3)], color=LINE, width=1.5)
    a.point((1, 1), color="ink", r=2.8)
    a.text((1, 1), "pure water", pos="above right", tick=True, gap=3)
    a.caption = "normal axes"
    t = (-14, -10, -7, -4, 0)
    names = [f"10^{{{n}}}" if n else "1" for n in t]
    pl.plot_frame(b, -14, 0, -14, 0, x=r"[\mathrm{H_3O^+}]", y=r"[\mathrm{OH^-}]", xunit="mol/L", yunit="mol/L",
                  xticks=(-14, -7, 0), yticks=t, xticklabels=names[::2], yticklabels=names)
    b.segment((-14, math.log10(KW) + 14), (0, math.log10(KW)), color=LINE, width=1.5)
    for x, words, colour, pos in ((-7, "pure water", "ink", "above right"), (-2, "0.010 mol/L acid", ACID, "left"),
                                  (-12, "0.010 mol/L hydroxide", BASE, "right")):
        b.point((x, math.log10(KW) - x), color=colour, r=2.8)
        b.text((x, math.log10(KW) - x), words, pos=pos, tick=True, gap=4, color=colour)
    b.caption = "axes in powers of ten"
