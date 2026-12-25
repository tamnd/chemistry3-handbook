"""M1, Chapter 10: check blocks."""

import math

from _m1_10 import page, strand, tip

from chb.figlib import FULL, figure


H = 2.35


@figure("m1-10-check-blocks", size=(FULL, H), aspect="auto", kind="particles",
        alt="Four samples with four chains each. P: all chains have five light beads, then five dark ones and a bright end. Q: two chains like that and two with light beads only and a black end. R: two "
            "chains with light beads only and a black end, two with dark beads only and a bright end. S: all chains have dark beads, light beads and dark beads, with bright ends at both sides.")
def which_order(c):
    page(c, FULL, H)
    both, first, second = "bbbbbaaaaa", "bbbbb", "aaaaa"
    cases = {"P": ((both, "pair"),) * 4, "Q": ((both, "pair"), (first, "dead"), (both, "pair"), (first, "dead")), "R": ((first, "dead"), (second, "pair"), (first, "dead"), (second, "pair")), "S": (("aaabbbbbbaaa", "pair"),) * 4}
    for k, (name, chains) in enumerate(cases.items()):
        x, y = 0.4 + 6.9 * (k % 2), 5.3 - 3.0 * (k // 2)
        c.label((x + 0.1, y - 0.8), name, pos="center", gap=0)
        for j, (kinds, end) in enumerate(chains):
            z = y - 0.55 * j
            if name == "S":
                strand(c, x + 1.0, z, kinds, end, step=0.27, start=False)
                c.segment((x + 1.0, z), (x + 1.27, z), color="ink", width=1.0)
                tip(c, (x + 1.0, z), "pair", a=math.pi)
            else:
                strand(c, x + 1.0, z, kinds, end, step=0.27)
