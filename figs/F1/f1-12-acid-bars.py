"""F1, Chapter 12, fig:apx-acid-bars. The share of ethanoic acid that has split at five concentrations."""

from _f1_12 import EXACT, SHORT
from _f1_12c import FIVE, SHARES

from chb.figlib import FULL, figure, tint

X, WIDE = 4.6, 12.6
NAMES = ("1", "0.1", "0.01", "0.001", "0.0001")
assert [float(n) for n in NAMES] == list(FIVE)


@figure("f1-12-acid-bars", size=(0.95 * FULL, 2.2), kind="graph",
        alt="Five bars of the same length for ethanoic acid with 1, 0.1, 0.01, 0.001 and 0.0001 mol per litre. The coloured part, the acid that has "
            "split, is 0.42, 1.3, 4.1, 12 and 34 percent of the length.")
def acid_bars(c):
    c.text((0, 7.9), "mol/L", pos="right", gap=0)
    c.text((X, 7.9), "split", pos="right", gap=0, color=SHORT)
    c.text((X + WIDE, 7.9), "whole", pos="left", gap=0, color=EXACT)
    for k, (name, f) in enumerate(zip(NAMES, SHARES)):
        y = 6.6 - 1.5 * k
        c.label((0, y), name, pos="right", gap=0)
        cut = X + WIDE * f
        c.polygon([(cut, y - 0.45), (X + WIDE, y - 0.45), (X + WIDE, y + 0.45), (cut, y + 0.45)], fill=tint(EXACT, 0.78), color=EXACT, width=0.8)
        c.polygon([(X, y - 0.45), (cut, y - 0.45), (cut, y + 0.45), (X, y + 0.45)], fill=SHORT, color=SHORT, width=0.8)
        c.label((X + WIDE, y), f"{100 * f:.2g}" + r"\,\%", pos="right", gap=6, color=SHORT)
