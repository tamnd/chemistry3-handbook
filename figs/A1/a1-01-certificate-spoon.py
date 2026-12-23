"""A1, Chapter 1, fig:qst-certificate. The portions in three certificates of NIST on one scale by tens."""

import csv
import math

from _a1 import ANALYTE, PRODUCT, STRUT, TITRANT, page

from chb.figlib import FULL, figure

with open("data/A1/srm-certificates/extract/portions.csv", encoding="utf-8") as fh:
    ROWS = list(csv.DictReader(fh))
GRAMS = {(r["material"], r["measured"]): float(r["portion_g"]) for r in ROWS}
SHOWN = (("SRM 1548b", "a mixed diet", ANALYTE, (("nitrogen", "nitrogen"), ("most elements", "most"), ("boron, chlorine, sulfur", "B, Cl, S"),
                                                 ("aluminium, silicon", "Al, Si"))),
         ("SRM 3233", "a breakfast cereal", TITRANT, (("iodine", "iodine"), ("many metals", "metals"), ("vitamin E", "vitamin E"))),
         ("SRM 84L", "one pure salt", PRODUCT, (("acid", "acid"),)))
ALL = [GRAMS[m, w] for m, _, _, items in SHOWN for w, _ in items]
assert len(ALL) == 8 and min(ALL) == 0.1 and max(ALL) == 10


@figure("a1-01-certificate-spoon", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three rows on one scale from 0.1 to 10 grams. A mixed diet: nitrogen 0.1, most elements 0.5, boron, chlorine and sulfur 1, aluminium and silicon 4 "
            "grams. A breakfast cereal: iodine 0.3, metals 0.5, vitamin E 10 grams. One pure salt: more than 0.3 grams.")
def spoons(c):
    page(c, FULL, 2.4)

    def x(g):
        return 4.2 + 4.3 * (math.log10(g) + 1)

    for g in (0.1, 0.2, 0.5, 1, 2, 5, 10):
        c.segment((x(g), 1.0), (x(g), 5.7), color="light", width=0.6)
        c.text((x(g), 0.7), STRUT + f"{g:g}", color="ink")
    c.text((x(1), 0.22), STRUT + "portion, g", color="mutedtext")
    for k, (code, name, colour, items) in enumerate(SHOWN):
        y = 4.75 - 1.5 * k
        c.segment((x(0.1), y), (x(10), y), color="muted", width=0.8)
        c.text((0.1, y + 0.25), STRUT + code, pos="right", color=colour)
        c.text((0.1, y - 0.25), STRUT + name, pos="right")
        for what, short in items:
            g = GRAMS[code, what]
            c.circle((x(g), y), 0.13, n=24, fill=colour, color="white", width=0.6)
            low = short == "metals"           # 0.3 and 0.5 g are near on this scale, so one label stands below
            c.text((x(g), y + (-0.1 if low else 0.1)), STRUT + short, pos="below" if low else "above", color=colour)
