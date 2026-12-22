"""F4, Chapter 11, fig:han-orders. The 24 ways to put four ranked groups on four places: 12 are R and 12 are S."""

import itertools

import numpy as np
from _f4_06 import polar
from _f4_11 import BAD, GOOD, badge, page, tint, turns

from chb.figlib import FULL, figure

PLACES = [(*polar(a, 0.943), 0.333) for a in (90, 210, 330)] + [(0.0, 0.0, -1.0)]


@figure("f4-11-twenty-four-orders", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="24 small pictures in two fields of 12. Each has three numbers round a circle and one number in the middle, which is the group "
            "behind. The left field has the letter R and the right field the letter S.")
def orders(c):
    page(c, FULL, 2.55)
    heap = {"R": [], "S": []}
    for four in itertools.permutations((1, 2, 3, 4)):               # the ranks on the places above, left, right, behind
        heap[turns([PLACES[four.index(n)] for n in (1, 2, 3, 4)])].append(four)
    assert len(heap["R"]) == len(heap["S"]) == 12
    for k, (name, colour) in enumerate((("R", GOOD), ("S", BAD))):
        x0 = 0.05 + 6.75 * k
        c.rounded_rect(x0, 0.05, x0 + 6.55, 6.4, 0.12, color=None, fill=tint(colour, 0.92), layer=0)
        c.text((x0 + 3.27, 5.98), rf"\strut \emph{{\textbf{{{name}}}}}: 12 ways", color=colour)
        for j, four in enumerate(sorted(heap[name], key=lambda f: (-f[3], f))):
            p = np.array([x0 + 0.97 + 1.54 * (j % 4), 4.75 - 1.85 * (j // 4)])
            for n, a in zip(four[:3], (90, 210, 330)):
                q = p + polar(a, 0.52)
                c.segment(p, q, width=1.0)
                badge(c, q, n, 0.18)
            badge(c, p, four[3], 0.15)
