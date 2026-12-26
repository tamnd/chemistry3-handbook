"""B1, Chapter 12, fig:dna-five-bases. The five bases with the marks of the edge that pairs: full gives a hydrogen atom, open takes one."""

import numpy as np
from _b1 import DNA, RNA, page, tint
from _b1_12 import EDGE, GREY, base, frame, heading, mark, protons, say
from chb.figlib import FULL, figure

H, S = 3.55, 0.44
NAMES = {"A": "adenine", "G": "guanine", "C": "cytosine", "T": "thymine", "U": "uracil"}


@figure("b1-12-field-five-bases", size=(FULL, H), kind="structure",
        alt="Five flat bases. Above, the large ones with two rings: adenine, A, and guanine, G. Below, the small ones with one ring: cytosine, C, thymine, T, and uracil, U. Marks stand at the right edge of each. From the top down, A has a full and an open one, and G an open and two full ones. C has a full and two open ones, and T and U an open and a full one. Thymine has a CH3 group at the far side, and uracil has none.")
def f(c):
    page(c, FULL, H)
    for letter, x, y in (("A", 4.6, 6.55), ("G", 10.0, 6.55), ("C", 3.6, 2.35), ("T", 8.0, 2.35), ("U", 12.1, 2.35)):
        ink = RNA if letter == "U" else DNA
        at = base(c, letter, frame((x, y), S), fill=tint(ink, 0.84))
        for n, what in EDGE[letter]:
            far = max(p[0] for k, p in at.items() if k in dict(EDGE[letter]))
            q = np.array([far + 0.92, at[n][1]])
            if what == "give":
                q[1] = protons(letter, n, at)[0][1]
            mark(c, q, what, ink, 0.12)
        left = min(p[0] for p in at.values())
        heading(c, left - 0.65, y + 0.75, letter, ink)
        say(c, x - 1.3, y - 1.75, NAMES[letter], ink)
    mark(c, (0.45, 8.55), "give", GREY, 0.12)
    say(c, 0.7, 8.55, "gives H", GREY, "right")
    mark(c, (0.45, 8.05), "take", GREY, 0.12)
    say(c, 0.7, 8.05, "takes H", GREY, "right")
    say(c, 0.3, 5.2, "large", GREY, "right")
    say(c, 0.3, 0.6, "small", GREY, "right")
