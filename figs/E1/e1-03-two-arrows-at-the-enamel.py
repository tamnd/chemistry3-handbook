"""E1, Chapter 3, fig:tee-arrows. Ions leave the crystal and come back, in two waters."""

from _e1 import page, tint
from _e1_03 import CALCIUM, PHOSPHATE, STRUT, WATER, block, ion

from chb.figlib import FULL, figure


@figure("e1-03-two-arrows-at-the-enamel", size=(FULL, 2.3), kind="particles",
        alt="The edge of a crystal in two waters. Left, near pH 7, five arrows point to the crystal and two away from it. Right, near pH 4.5, two arrows point to it and five "
            "away from it.")
def arrows(c):
    page(c, FULL, 2.3)
    for k, (words, inn, out, below) in enumerate((("near pH 7", 5, 2, "more come than go"), ("near pH 4.5", 2, 5, "more go than come"))):
        x = 0.2 + 6.75 * k
        c.text((x + 3.15, 5.45), STRUT + words)
        block(c, x, 0.8, x + 6.3, 5.1, "", WATER, 0.88)
        for j in range(2):
            for i in range(7):
                ion(c, (x + 0.51 + 0.88 * i, 1.22 + 0.8 * j), "Ca" if (i + j) % 2 == 0 else ("OH" if (i, j) in ((3, 0), (4, 1)) else "PO4"))
        for i in range(7):
            px, up = x + 0.51 + 0.88 * i, (i * 3) % 7 < out
            colour = CALCIUM if i % 2 else PHOSPHATE
            y = 4.55 if up else 4.0 - 0.0 * i
            a, b = (2.6, 3.75), (3.75, 2.6)
            p, q = a if up else b
            c.arrow((px, p), (px, q), color="#BE123C" if up else "#0F6868", width=1.8)
            c.circle((px, 4.2), 0.2, color=colour, fill=tint(colour, 0.7), width=0.7)
        c.text((x + 3.15, 0.35), STRUT + below)
