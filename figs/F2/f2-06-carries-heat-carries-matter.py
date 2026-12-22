"""F2, Chapter 6, fig:bat-carries-heat-carries-matter. The same number of molecules of a reagent and the same heat, before and after the stirring. Counts are equal and checked."""

import random

from _f2_06 import COLD, HOT, bar, mix

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

N = 36


@figure("f2-06-carries-heat-carries-matter", size=(FULL, 2.6), panels=2, kind="particles",
        alt="Two glasses with the same 36 molecules of a reagent as dots. In the still glass all of them are in a small cloud under the place where the drop fell in, and the liquid is "
            "warm in a thin layer at the ground only. In the stirred glass the dots are spread over the whole liquid, and it has one colour, a little warmer than before.")
def carries(a, b):
    rnd = random.Random(11)
    count = []
    for c, cap in ((a, "still"), (b, "stirred")):
        c.view(-8, 8, -1.2, 9.4)
        c.caption = cap
        n = 40
        for i in range(n):
            z = i / n
            t = max(0.0, 1 - z / 0.16) if c is a else 0.08
            c.path([(-5, 7 * z), (5, 7 * z), (5, 7 * z + 0.2), (-5, 7 * z + 0.2)], closed=True, color=None, fill=mix(mix(COLD, "#FFFFFF", 0.7), mix(HOT, "#FFFFFF", 0.45), t))
        c.segment((-5, 7.0), (5, 7.0), color=COLD, width=0.8)
        c.path([(-5, 8.8), (-5, 0), (5, 0), (5, 8.8)], width=1.4)
        got = []
        while len(got) < N:
            p = (rnd.gauss(0, 0.75), 5.6 + rnd.gauss(0, 0.6)) if c is a else (rnd.uniform(-4.6, 4.6), rnd.uniform(0.9, 6.6))
            if 0.9 < p[1] < 6.75 and all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.09 for q in got):
                got.append(p)
                c.circle(p, 0.15, fill="ink", color=None)
        count.append(len(got))
        bar(c, (0, 0.4), w=2.6)
    assert count[0] == count[1] == N
    a.text((5.3, 0.5), "hot", pos="right", gap=0, size="small", color=HOT)
    a.text((5.3, 5.8), "too much", pos="right", gap=0, size="small")
    a.text((5.3, 5.0), "here", pos="right", gap=0, size="small")
    a.segment((5.2, 5.6), (1.9, 5.6), width=0.6)
    b.path([(-1.8, 0.35), (-3.9, 0.9), (-4.3, 3.2), (-3.2, 5.6), (-0.8, 5.9)], arrow="->", smooth=True, width=1.2, color=HOT)
    b.path([(1.8, 0.35), (3.9, 0.9), (4.3, 3.2), (3.2, 5.6), (0.8, 5.9)], arrow="->", smooth=True, width=1.2, color=HOT)
    ch.not_to_scale(b, (5.2, -0.9), pos="left")
