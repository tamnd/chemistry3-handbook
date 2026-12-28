"""B3, Chapter 8, fig:cdn-wobble. G with C and G with U, for the third letter of the word. In the second pair the bases slide until the groups are 2.85 angstroms apart, as in b3-02-right-and-wrong-pairs."""

import re

import _b3_02 as two
from _b3 import RNA, page, tint
from _b3_01 import words
from _b3_strand import FILL
from chb.figlib import FULL, figure

two.ATOMS["U"] = {k: v for k, v in two.ATOMS["T"].items() if k != "C7"}
two.BONDS["U"] = re.sub(r" ?C5-C7", "", two.BONDS["T"])
two.GIVES["U"], two.RINGS["U"] = two.GIVES["T"], two.RINGS["T"]
S = 0.52


def slide():
    """The shift of the two bases that brings O6 to N3 and N1 to O2, 2.85 angstroms each."""
    g, u = two.ATOMS["G"], two.ATOMS["U"]
    best = None
    for i in range(61):
        for j in range(-20, 21):
            x, y = i * 0.05, j * 0.05
            level = sum((g[m][0] - u[n][0] - x) ** 2 for m, n in (("O6", "N3"), ("N1", "O2")))
            far = [((g[m][0] - u[n][0] - x) ** 2 + (g[m][1] + u[n][1] + y) ** 2) ** 0.5 for m, n in (("O6", "N3"), ("N1", "O2"))]
            miss = sum((d - 2.85) ** 2 for d in far) + 0.02 * level
            if best is None or miss < best[0]:
                best = miss, x, y
    return best[1:]


@figure("b3-08-one-word-many-partners", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Two pairs of bases. G with C has three hydrogen bonds. G with U has two, and the U is shifted against the G. In both pairs the G belongs to the transfer RNA and the other base to the message.")
def one_word(c):
    page(c, FULL, 2.75)
    half = 5.37 * S
    for b, x, title, links in (("C", 3.4, "the word ends with C", (("O6", "HN4"), ("HN1", "N3"), ("HN2", "O2"))), ("U", 10.1, "the word ends with U", (("O6", "HN3"), ("HN1", "O2")))):
        y = 3.55
        dx, dy = slide() if b == "U" else (0, 0)
        for u in (-1, 1):
            c.segment((x + u * half, y - 1.7), (x + u * half, y + 2.1), color="#94A3B8", width=1.0, dash="dashed")
        p = two.base(c, "G", two.frame((x, y), S, False, (-dx / 2, dy / 2)), tint(RNA, 0.86), room=0.155)
        q = two.base(c, b, two.frame((x, y), S, True, (dx / 2, dy / 2)), tint(FILL[b], 0.6), room=0.155)
        for m, n in links:
            two.dots(c, p[m], q[n], a=0.14, b=0.14)
        for at in (p, q):
            c.circle(at["C1'"], 0.09, fill="#475569", color="white", width=0.6)
        words(c, x, 6.55, title)
        words(c, x - 1.6, 0.95, "G of the")
        words(c, x - 1.6, 0.5, "transfer RNA")
        words(c, x + 1.6, 0.95, f"{b} of the")
        words(c, x + 1.6, 0.5, "message")
