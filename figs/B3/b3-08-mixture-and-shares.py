"""B3, Chapter 8, fig:cdn-mixture. Shares of the words in a message of three parts U and one part G by chance, and of the amino acids. Computed with data/B3/genetic-code."""

import itertools

from _b3 import note, page
from _b3_01 import plot, words
from _b3_08 import CODE, SHORT, ink, pale
from chb.figlib import FULL, figure


@figure("b3-08-mixture-and-shares", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Left: bars for eight words. UUU has 42.2 percent; UUG, UGU and GUU have 14.1 each; UGG, GUG and GGU 4.7 each; GGG 1.6. Right: bars for the amino acids: Phe 42, Val 19, Leu 14, Cys 14, Gly 6 and Trp 5 percent.")
def mixture(c):
    page(c, FULL, 3.1)
    order = ["UUU", "UUG", "UGU", "GUU", "UGG", "GUG", "GGU", "GGG"]
    share = {"".join(w): 100 * 0.75 ** w.count("U") * 0.25 ** w.count("G") for w in itertools.product("UG", repeat=3)}
    total = {}
    for w in order:
        total[CODE[w]] = total.get(CODE[w], 0) + share[w]
    names = sorted(total, key=lambda a: -total[a])
    for x, wide, keys, val, label, what in ((1.2, 6.5, order, share, lambda k: k, "the word"), (8.7, 4.6, names, total, lambda k: SHORT[k], "the amino acid")):
        at = plot(c, x, 1.25, wide, 5.6, (0, len(keys)), (0, 50), [], [0, 10, 20, 30, 40, 50], "", "share, \\%")
        for k, key in enumerate(keys):
            a = CODE.get(key, key)
            p, q = at(k + 0.12, 0), at(k + 0.88, val[key])
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=pale(a, 0.6), color=ink(a), width=1.0)
            words(c, (p[0] + q[0]) / 2, q[1], f"{val[key]:.1f}" if len(keys) == 8 else f"{val[key]:.0f}", "above", gap=2)
            words(c, (p[0] + q[0]) / 2, 0.92, label(key), size="footnotesize")
        words(c, x + wide / 2, 0.35, what)
    note(c, 13.3, 6.4, "computed")
