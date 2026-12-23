"""S14, Chapter 7, fig:rng-problem-forms. Six rings with two dark marks and one light mark."""

import itertools

from _s14 import page
from _s14_07 import ring, same

from chb.figlib import FULL, figure

RINGS = {"A": (1, 2, 3), "B": (4, 5, 6), "C": (1, 2, 5), "D": (3, 2, 5), "E": (2, 1, 3), "F": (5, 1, 3)}          # light, dark, dark
M = {k: {v[0]: "light", v[1]: "dark", v[2]: "dark"} for k, v in RINGS.items()}
assert {a + b for a, b in itertools.combinations(M, 2) if same(M[a], M[b])} == {"AB", "CD"}


@figure("s14-07-problem-forms", size=(FULL, 1.3), kind="drawing",
        alt="Six rings of six with one light and two dark marks each. With the top corner as 1 and counted like a clock: A light at 1, dark at 2 and 3. B "
            "light at 4, dark at 5 and 6. C light at 1, dark at 2 and 5. D light at 3, dark at 2 and 5. E light at 2, dark at 1 and 3. F light "
            "at 5, dark at 1 and 3.")
def forms(c):
    page(c, FULL, 1.3)
    for k, (name, marks) in enumerate(M.items()):
        x = 1.13 + 2.24 * k
        ring(c, (x, 2.0), 0.82, marks=marks)
        c.text((x, 0.4), name)
