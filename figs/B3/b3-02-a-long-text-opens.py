"""B3, Chapter 2, fig:dhm-long-opens. The gene of insulin at four temperatures in 0.05 mol/L of salt. A pair is drawn open when it is open for more than half of the time in the model of _b3_02.closed_pairs."""

import math

from _b3 import DNA, note, page
from _b3_01 import words
from _b3_02 import SOFT, closed_pairs, rows
from _b3_numbers import gene
from _b3_strand import gene_line
from chb.figlib import FULL, figure

WANT = {80: [(1, 1), (1416, 1431)], 86: [(1, 25), (546, 582), (743, 762), (1403, 1431)], 88: [(1, 53), (542, 770), (1401, 1431)],
        91: [(1, 402), (534, 791), (898, 963), (1284, 1431)]}


@figure("b3-02-a-long-text-opens", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Four lines for the gene. At 80 degrees only the right end is open. At 86 degrees both ends and two short places in the second intron are open. At 88 degrees these two are one large loop. At 91 degrees the left part, a large loop, a small loop and the right end are open, and three pieces are closed.")
def long_opens(c):
    page(c, FULL, 3.3)
    x0, wide = 1.75, 11.4
    at = lambda n: x0 + (n - 1) * wide / 1430
    for j, t in enumerate(WANT):
        y = 7.35 - 1.45 * j
        open_ = rows(closed_pairs(gene(), t))
        if open_ != WANT[t]:
            raise ValueError(f"at {t} degrees: {open_}")
        words(c, 0.15, y, f"{t} °C", "right")
        last = 1
        for a, b in [*open_, (1432, 1432)]:
            if a > last:
                c.segment((at(last), y), (at(min(a, 1431)), y), color=DNA, width=5)
            last = b
        for a, b in open_:
            if a == b:
                continue
            u, v = at(a), at(b)
            high = min(0.42, 0.2 + 0.18 * (v - u))
            for s, ink in ((1, DNA), (-1, SOFT)):
                if a == 1 or b == 1431:
                    # an end: the two strands part and do not meet again
                    p, q = (v, u) if a == 1 else (u, v)
                    pts = [(p + (q - p) * k / 20, y + s * high * (1 - math.exp(-6 * k / 20)) + s * 0.05 * math.sin(k * abs(q - p) * 0.9) * k / 20) for k in range(21)]
                else:
                    pts = [(u + (v - u) * k / 20, y + s * high * math.sin(math.pi * k / 20) ** 0.6) for k in range(21)]
                c.path(pts, color=ink, width=1.5)
    gene_line(c, x0, 1.45, wide, 0.4, marks=False)
    note(c, 13.15, 0.35, "computed, not measured")
