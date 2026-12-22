"""F1, Chapter 11, fig:cha-stirling. ln N! as strips and as an area, and the error of the short formula."""

import math

from _f1_11 import HEAVY, LIGHT

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


@figure("f1-11-stirling", size=(FULL, 2.4), aspect="auto", panels=2, share=False, kind="graph",
        alt="Left: eleven strips of width 1 with the heights ln 2 to ln 12, and the curve ln x, which cuts through their tops. Right: the error of the "
            "short formula in percent over N, on two logarithmic axes. It falls from 14 percent at 10 to 0.9 at 100 and to 0.07 at 1000.")
def stirling(a, b):
    a.caption = "strips and curve"
    pl.plot_frame(a, 1, 12.4, 0, 2.8, x="x", y=r"\ln x", xticks=(1, 4, 8, 12), yticks=(0, 1, 2), grid=False)
    for k in range(2, 13):
        y = math.log(k)
        under = [(k - 1 + i / 10, math.log(k - 1 + i / 10)) for i in range(11)]
        a.polygon([(k - 1, 0), *under, (k, 0)], fill=tint(LIGHT, 0.65), color="none", width=0)
        a.polygon([*under, (k - 1, y)], fill=tint(HEAVY, 0.45), color="none", width=0)
        a.path([(k - 1, 0), (k - 1, y), (k, y), (k, 0)], color="muted", width=0.6)
    a.path([(1 + i / 20, math.log(1 + i / 20)) for i in range(221)], color=LIGHT, width=1.8)
    b.caption = "error"
    exact = {n: math.lgamma(n + 1) for n in (10, 100, 1000, 10 ** 6)}
    assert [f"{100 * (1 - (n * math.log(n) - n) / e):.1g}" for n, e in exact.items()] == ["1e+01", "0.9", "0.07", "6e-05"]
    assert f"{exact[100]:.2f} {100 * math.log(100) - 100:.2f}" == "363.74 360.52"
    pl.plot_frame(b, 1, 4, -2.4, 1.5, x="N", y="", xticks=(1, 2, 3, 4), xticklabels=("10", "100", "1,000", "10,000"), yticks=(-2, -1, 0, 1),
                  yticklabels=(r"0.01\,\%", r"0.1\,\%", r"1\,\%", r"10\,\%"))
    curve = [10 ** (1 + i / 20) for i in range(61)]
    b.path([(math.log10(n), math.log10(100 * (1 - (n * math.log(n) - n) / math.lgamma(n + 1)))) for n in curve], color=HEAVY, width=1.8)
