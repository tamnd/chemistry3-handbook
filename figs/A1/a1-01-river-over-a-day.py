"""A1, Chapter 1, fig:qst-river. Ammonium in a river over two days, with the bottle at nine and the mean."""

import numpy as np
from _a1 import ANALYTE, STRUT, WRONG, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def river(t):
    a = 2 * np.pi * (np.asarray(t, float) - 9) / 24
    return 2 + 0.85 * np.cos(a) + 0.15 * np.cos(2 * a)


T = np.linspace(0, 48, 481)
assert abs(river(9) - 3) < 1e-12 and abs(river(T[:-1]).mean() - 2) < 1e-9 and river(T).max() <= 3 + 1e-12


@figure("a1-01-river-over-a-day", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A curve of ammonium over two days. It goes up in the morning to 3.0 milligrams in a litre at nine, and falls to about 1.3 at night. Two red bottles "
            "stand at nine on both days, on top of the curve. A dashed line shows the mean, 2.0.")
def day(c):
    page(c, FULL, 2.3)
    f = ph.Frame(c, (0, 48), (0, 3.6), box=(1.0, 0.95, 13.0, 5.2))
    c.text((1.2, 5.5), STRUT + "ammonium, mg/L", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=(0, 9, 24, 33, 48), xticklabels=("0", "9", "24", "9", "24"), yticks=(0, 1, 2, 3), grid=False)
    c.segment(f(24, 0), f(24, 3.4), color="light", width=0.8)
    c.segment(f(0, 2), f(48, 2), color="muted", width=1.0, dash="dashed")
    c.text(f(47.8, 2), STRUT + "mean 2.0", pos="above left", color="mutedtext")
    f.curve((T, river(T)), color=ANALYTE, width=2.0)
    for t in (9, 33):
        x, y = f(t, river(t))
        c.segment((x, y), f(t, 0), color=WRONG, width=0.7, dash="dotted")
        c.circle((x, y), 0.13, n=24, fill=WRONG, color=None)
        c.text((x, y + 0.08), STRUT + "bottle, 3.0", pos="above", color=WRONG)
    for t, w in ((12, "first day"), (36, "second day")):
        c.text((f(t, 0)[0], 0.22), STRUT + w + ", hour", color="mutedtext")
