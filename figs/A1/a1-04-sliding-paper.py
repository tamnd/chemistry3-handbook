"""A1, Chapter 4, fig:spc-sliding-paper. One strip with a corner and four arms, in three places on the sheet with the lines of the water."""

import math

from _a1_04 import LINE, STRUT, W, page, solve
from _a1_04_lines import meet, species, water

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOW = -9
ROWS = (("A", "ethanoic acid, 0.1 mol/L", 4.757, 0.1, 0), ("B", "ethanoic acid, 0.001 mol/L", 4.757, 0.001, 0), ("C", "ammonium ion, 0.1 mol/L", 9.25, 0.1, 1))
PH = [solve([((pk,), ct, z)], 0, ct * z) for _, _, pk, ct, z in ROWS]
assert [round(p, 2) for p in PH] == [2.88, 3.91, 5.12]


@figure("a1-04-sliding-paper", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Three equal sheets with the two crossing lines of the water. On each lies the same yellow strip with a corner and four arms. In A its corner is at pH 4.76 and "
            "the height -1, in B at pH 4.76 and -3, in C at pH 9.25 and -1. A ring marks where the rising arm meets the falling line of the water: pH 2.88, 3.91 and 5.12.")
def strips(c):
    page(c, FULL, 2.35)
    for i, ((name, words, pk, ct, _), p) in enumerate(zip(ROWS, PH, strict=True)):
        x0 = 0.75 + i * (W - 0.5) / 3
        f = ph.Frame(c, (0, 14), (LOW, 0), box=(x0, 0.95, x0 + 3.6, 4.7))
        top = math.log10(ct)
        (a, b), (d, e) = f(pk - 4.6, top - 5.4), f(pk + 4.6, top + 0.75)
        c.polygon([(a, b), (d, b), (d, e), (a, e)], fill="#FBEFC9", color="#D9B44A", width=0.8, layer=0)
        f.axes("", "", "", "", xticks=(0, 7, 14), yticks=(-8, -4, 0), yticklabels=("$-8$", "$-4$", "0"))
        water(f, c, 0, 14, LOW)
        for k in (0, 1):
            species(f, (pk,), ct, k, pk - 4.6, pk + 4.6, top - 5.4, 2.2, color=LINE[0] if k == 0 else LINE[3])
        c.circle(f(pk, top), 0.07, n=16, fill="#B45309", color="#B45309", width=0.5)
        meet(c, f, p, -p, 0.11)
        c.text((x0 + 1.8, 5.45), STRUT + f"\\textbf{{{name}}}")
        c.text((x0 + 1.8, 5.05), STRUT + words, color="mutedtext", size="small")
        c.text((x0 + 1.8, 0.2), f"crossing: pH {p:.2f}", color="mutedtext", size="small")
