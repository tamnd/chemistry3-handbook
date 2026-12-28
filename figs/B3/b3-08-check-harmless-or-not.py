"""B3, Chapter 8, fig:cdn-check-harmless. Check question: four changes of one letter in a message that is invented for this page."""

from _b3 import page
from _b3_01 import lines
from _b3_08 import CODE, beads, block, word_strip
from _b3_strand import end
from chb.figlib import FULL, figure

TEXT = "AUGCUCGAAUUAAUCCAG"
HITS = {"A": (5, "A"), "B": (7, "U"), "C": (10, "A"), "D": (12, "G")}


@figure("b3-08-check-harmless-or-not", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="The message AUG CUC GAA UUA AUC CAG with the chain Met Leu Glu Leu Ile Gln. Four changes are marked. A: the sixth letter C becomes A. B: the eighth letter A becomes U. C: the eleventh letter U becomes A. D: the thirteenth letter A becomes G. Below the blocks CU, GU, UA and AU of the square.")
def harmless(c):
    page(c, FULL, 2.9)
    w, x = 0.66, 0.9
    end(c, x - 0.1, 5.6, "5", "left")
    mid = word_strip(c, x, 5.6, TEXT, w=w, h=0.6)
    end(c, x + w * len(TEXT) + 0.1, 5.6, "3", "right")
    beads(c, mid[0], 4.35, "".join(CODE[TEXT[k:k + 3]] for k in range(0, 18, 3)), step=3 * w, r=0.36)
    for name, (k, new) in HITS.items():
        u = x + (k + 0.5) * w
        c.arrow((u, 6.4), (u, 5.98), color="#BE123C", width=1.3)
        lines(c, u, 7.05, (name, f"{TEXT[k]} to {new}"), colour="#BE123C", line=0.4)
    for j, two in enumerate(("CU", "GU", "UA", "AU")):
        block(c, 0.9 + 3.1 * j, 3.3, two, w=2.5, line=0.68)
