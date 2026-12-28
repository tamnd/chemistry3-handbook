"""B3, Chapter 9, fig:rbs-ladder. Shares of errors of four steps on one scale of powers of ten."""

import math

from _b3 import PROTEIN, RNA, note, page, tint
from _b3_01 import plot, words
from chb.figlib import FULL, figure

STEPS = (("copying DNA", 2.2e-10, 2.2e-10, "#1D4ED8", "1 in 4.5 billion letters"),
         ("loading", 1e-6, 1e-6, "#A16207", "1 in a million"),
         ("making the message", 2.3e-5, 5.2e-5, RNA, "1 in 19,000 to 43,000 letters"),
         ("the ribosome", 1e-4, 1e-3, PROTEIN, "1 in 1000 to 10,000 words"))


@figure("b3-09-ladder-of-errors", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Four marks on a scale of powers of ten from 10 to the minus 10 to 10 to the minus 2. Copying DNA: 2.2 times 10 to the minus 10 for a letter. Loading: about 10 to the minus 6. Making the message: 2.3 to 5.2 times 10 to the minus 5. The ribosome: 10 to the minus 4 to 10 to the minus 3 for a word.")
def ladder(c):
    page(c, FULL, 2.75)
    ticks = range(-10, -1, 2)
    at = plot(c, 4.0, 1.3, 9.0, 5.0, (-10.4, -1.6), (0, 4.2), ticks, (), "share of errors", xwords=[f"$10^{{{k}}}$" for k in ticks])
    for k in ticks:
        c.segment(at(k, 0), at(k, 4.2), color="#E2E5E9", width=0.6)
    for j, (name, a, b, ink, text) in enumerate(STEPS):
        y = 3.75 - j
        p, q = at(math.log10(a), y), at(math.log10(b), y)
        words(c, 3.85, p[1], name, "left", ink)
        c.segment((p[0], p[1]), (q[0] + 0.001, q[1]), color=tint(ink, 0.35), width=9)
        for r in {p, q}:
            c.circle(r, 0.15, fill=ink, color="white", width=0.8)
        m = (p[0] + q[0]) / 2
        words(c, max(m, 6.4) if j == 0 else min(m, 10.4), p[1] - 0.45, text, colour="mutedtext")
    note(c, 13.0, 6.6, "measured")
