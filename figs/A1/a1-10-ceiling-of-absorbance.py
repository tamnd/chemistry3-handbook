"""A1, Chapter 10, fig:bee-ceiling. What an instrument reads with 0.1, 1 and 5 percent of stray light."""

import math

import numpy as np
from _a1_10 import ANALYTE, STRUT, TITRANT, W, WRONG, page, stray, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = ((0.001, ANALYTE, "3", r"0.1\,\%"), (0.01, TITRANT, "2", r"1\,\%"), (0.05, WRONG, "1.3", r"5\,\%"))
for s, _, top, _ in ROWS:
    assert f"{-math.log10(s):.1f}".replace(".0", "") == top
assert [f"{stray(a, 0.01):.3f}" for a in (1, 2, 3)] == ["0.963", "1.701", "1.959"]


@figure("a1-10-ceiling-of-absorbance", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Reading against true absorbance from 0 to 4. With 0.1 percent of stray light the line flattens toward 3, with 1 percent toward 2 and with 5 percent toward 1.3. Thin dashed "
            "lines mark the three ceilings.")
def ceiling(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 4), (0, 3.4), box=(0.9, 1.3, 9.9, 6.8))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4), xticklabels=("0", "1", "2", "3", "4"), yticks=(0, 1, 2, 3), yticklabels=("0", "1", "2", "3"), grid=True)
    f.curve(((0, 3.4), (0, 3.4)), color="muted", width=0.8)
    t = np.linspace(0, 4, 160)
    for s, colour, top, words in ROWS:
        y = f(0, -math.log10(s))[1]
        c.segment((0.9, y), (10.1, y), color=colour, width=0.8, dash="dashed")
        f.curve((t, stray(t, s)), color=colour, width=2.2)
        c.text((10.25, y), STRUT + f"ceiling {top}", pos="right", color=colour)
        c.text((10.25, y - 0.42), STRUT + words + " stray", pos="right", color=colour)
    c.text((9.9, 0.35), STRUT + "true absorbance", pos="left", color="mutedtext")
    yaxis(c, "reading", 7.25)
