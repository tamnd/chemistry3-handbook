"""E1, Chapter 2, fig:hai-pieces-from-a-comb. Pieces broken off a lock against the strokes of a comb (davies2026), on a scale of powers of ten."""

import math

from _e1 import page
from _e1_02 import STRUT, rows

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

BARE, BLEACH = "#0F6868", "#C2410C"
WORDS = {"BL": "bleached, plain solution", "UT": "never bleached, plain solution", "BLS": "bleached, silicones", "BLSC": "bleached, conditioner",
         "UTS": "never bleached, silicones", "UTSC": "never bleached, conditioner"}
AT5000 = {"BL": 523, "UT": 207, "BLS": 89, "BLSC": 23, "UTS": 13, "UTSC": 11}


def pieces(row, strokes):
    """The curve of the paper: the logarithm of the count goes from ln_N0 to ln_Nend with the number of strokes."""
    a, b, k = (float(row[x]) for x in ("ln_N0", "ln_Nend", "ln_alpha"))
    return math.exp(b - (b - a) * math.exp(-strokes / math.exp(k)))


@figure("e1-02-pieces-from-a-comb", size=(FULL, 2.75), kind="graph",
        alt="Six curves of the number of broken pieces against the strokes from 0 to 5000, on a scale of powers of ten. At 5000 strokes they are at 523 and 89 and 23 for "
            "bleached hair, and at 207, 13 and 11 for hair that was never bleached. The two highest are the ones with the plain solution.")
def comb(c):
    page(c, FULL, 2.75)
    data = {r["sample"]: r for r in rows("data/E1/hair-combing/extract/fits.csv")}
    f = pl.Frame(c, (0, 5000), (-0.2, 3), box=(1.35, 0.7, 7.9, 6.3))
    f.axes(x=r"\text{strokes of the comb}", y=r"\text{pieces}", xticks=range(0, 5001, 1000), yticks=range(4), yticklabels=["1", "10", "100", "1000"])
    for name, row in data.items():
        assert round(pieces(row, 5000)) == AT5000[name], (name, pieces(row, 5000))
        colour = BLEACH if name.startswith("BL") else BARE
        pts = [(s, math.log10(pieces(row, s))) for s in range(0, 5001, 50)]
        c.path([f(s, v) for s, v in pts if v >= -0.2], color=colour, width=1.6, dash={"C": "dotted", "S": "dashed"}.get(name[-1]))
        y = f(5000, math.log10(AT5000[name]))[1] + {"UTS": 0.04, "UTSC": -0.33}.get(name, 0)
        c.text((8.05, y), STRUT + WORDS[name], pos="right", gap=0, color=colour)
