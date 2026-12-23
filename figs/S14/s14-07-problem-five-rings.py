"""S14, Chapter 7, fig:rng-problem-five-rings. Five rings with all their letters and without lone pairs."""

import numpy as np
from _s14 import page
from _s14_07 import SHARED, corners

from chb.figlib import FULL, elements, figure

RINGS = (("benzene", ["CH"] * 6, (0, 2, 4)), ("cyclohexane", ["CH_2"] * 6, ()), ("cyclohexene", ["CH", "CH"] + ["CH_2"] * 4, (0,)),
         ("triazine", ["N", "CH"] * 3, (0, 2, 4)), ("sulfur", ["S"] * 8, ()))


@figure("s14-07-problem-five-rings", size=(FULL, 1.75), kind="structure",
        alt="Five rings with letters. Benzene: six CH with double lines at every second side. Cyclohexane: six CH2 and only single lines. Cyclohexene: two CH "
            "with a double line between them and four CH2. Triazine: N and CH in turn, with double lines at every second side. Sulfur: eight S and "
            "only single lines.")
def five(c):
    page(c, FULL, 1.75)
    for k, (name, atoms, double) in enumerate(RINGS):
        at, n = np.array([1.38 + 2.68 * k, 2.55]), len(atoms)
        p = corners(at, 0.98, n)
        for i in range(n):
            a, b = p[i], p[(i + 1) % n]
            u = (b - a) / np.linalg.norm(b - a)
            w = np.array([-u[1], u[0]])
            w = w if w @ (at - a) > 0 else -w
            g = 0.2 if n == 8 else 0.29
            for s in ((0.0, 0.11) if i in double else (0.0,)):
                c.segment(a + g * u + s * w, b - g * u + s * w, color=SHARED, width=1.2)
        for q, word in zip(p, atoms, strict=True):
            c.label(q, rf"\mathrm{{{word}}}", pos="center", size="footnotesize", color=elements.word_colour(word.replace("H", "").replace("_2", "")))
        c.text((at[0], 0.45), r"\strut " + name, size="small")
