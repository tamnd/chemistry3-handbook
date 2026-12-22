"""F3, Chapter 1, fig:val-offset-and-factor. A wrong zero shifts the line of a balance, and a wrong factor tilts it. The moving
picture is interactive/offset-and-factor."""

from _f3_01 import MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CASES = (("a wrong zero", 1.0, 20.0), ("a wrong factor", 1.25, 0.0))       # the factor c and the zero z in g


@figure("f3-01-offset-and-factor", size=(FULL, 2.4), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two graphs of the display against the mass, from 0 to 100 grams. The dashed line of a balance without fault goes through "
            "zero. In the first graph the line of the balance lies above it by 20 grams everywhere. In the second it begins at zero and "
            "is higher by a quarter of the mass, 10 grams at 40 and 20 grams at 80.")
def offset_and_factor(cs):
    for c, (words, k, z) in zip(cs, CASES, strict=True):
        f = ph.Frame(c, (0, 100), (0, 130))
        f.axes("", "", xticks=(0, 40, 80), yticks=(0, 40, 80, 120), over=(2, 4))
        c.segment(f(0, 0), f(100, 100), width=1.0, dash="dashed")
        c.segment(f(0, z), f(100, k * 100 + z), color=READ, width=1.8)
        for m in (40, 80):
            c.arrow(f(m, m), f(m, k * m + z), color=MEAN, width=1.3)
            c.text(f(m - 1, k * m + z + 9), f"+{k * m + z - m:.0f} g", pos="left", gap=0, color=MEAN)
        c.text(f(0, 143), "Display (g)", pos="right", gap=0)
        c.text(f(50, -27), "Mass on the pan (g)", pos="center")
        c.caption = words
