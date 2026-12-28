"""B3, Chapter 8, fig:cdn-problem-two-letters. Problem: the amino acids that a mixture of three parts A and one part C gives. Computed with data/B3/genetic-code, as in the example with U and G."""

import itertools

from _b3 import note, page
from _b3_01 import plot, words
from _b3_08 import CODE, SHORT, ink, pale
from chb.figlib import FULL, figure


@figure("b3-08-problem-two-letters", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars for the amino acids from a mixture of three parts A and one part C: lysine 42.2 percent, threonine 18.8, asparagine 14.1, glutamine 14.1, proline 6.2 and histidine 4.7 percent.")
def two_letters(c):
    page(c, FULL, 2.6)
    total = {}
    for t in itertools.product("AC", repeat=3):
        a = CODE["".join(t)]
        total[a] = total.get(a, 0) + 100 * 0.75 ** t.count("A") * 0.25 ** t.count("C")
    names = sorted(total, key=lambda a: -total[a])
    at = plot(c, 1.3, 1.1, 9.0, 4.7, (0, len(names)), (0, 50), [], [0, 10, 20, 30, 40, 50], "", "share, \\%")
    for k, a in enumerate(names):
        p, q = at(k + 0.15, 0), at(k + 0.85, total[a])
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=pale(a, 0.6), color=ink(a), width=1.0)
        words(c, (p[0] + q[0]) / 2, q[1], f"{total[a]:.1f}", "above", gap=2)
        words(c, (p[0] + q[0]) / 2, 0.75, SHORT[a])
    note(c, 13.3, 5.8, "computed")
