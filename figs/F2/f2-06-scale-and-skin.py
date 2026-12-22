"""F2, Chapter 6, fig:bat-scale-and-skin. The surface for each litre against the size, one over the third root of n."""

import math

from _f2_06 import COLD, HOT, frame

from chb.figlib import FULL, figure


@figure("f2-06-scale-and-skin", size=(FULL * 0.9, 2.6), kind="graph",
        alt="The surface for each litre against the size of a vessel, from 1 to 100 times, with the steps on the lower axis as powers. The curve falls from 1 at the size 1 to 0.79 at the size 2, "
            "to 0.46 at the size 10 and to 0.22 at the size 100.")
def skin(c):
    q = frame(c, (0, 2), (0, 1.1), [math.log10(n) for n in (1, 2, 5, 10, 20, 50, 100)], (0, 0.5, 1), "how many times larger", "surface for each litre",
              size=(14.4, 6.8), at=(1.3, 1.4), xtext=("1", "2", "5", "10", "20", "50", "100"))
    c.path([q(i / 50, 10 ** (-i / 150)) for i in range(101)], color=COLD, width=2.0)
    for n, words in ((1, ""), (2, "0.79"), (10, "0.46"), (100, "0.22")):
        u, v = math.log10(n), n ** (-1 / 3)
        assert not words or f"{v:.2f}" == words
        c.segment(q(u, 0), q(u, v), width=0.8, dash="dashed", color="muted")
        c.circle(q(u, v), 0.13, fill=HOT, color=None)
        if words:
            p = q(u, v)
            c.text((p[0] - (0.15 if n == 100 else 0), p[1] + 0.45), words, gap=0, size="small", color=HOT)
