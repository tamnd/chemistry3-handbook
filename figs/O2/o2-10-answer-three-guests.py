"""O2, Chapter 10, fig:dir-answer-three. The factors of the free places of three rings, by multiplying those of Taylor."""

import math

from _o2 import page
from _o2_10 import CENTRE, FACTOR, OUT, Ring, say, tag, tint

from chb.figlib import FULL, figure

H = 2.3
T, L = FACTOR["toluene"], FACTOR["chlorobenzene"]
RINGS = (("A", "CH3", 3, "CH3", {2: T[0] * T[0], 4: T[2] * T[0], 6: T[0] * T[2], 5: T[1] * T[1]}),
         ("B", "CH3", 4, "Cl", {2: T[0] * L[1], 6: T[0] * L[1], 3: T[1] * L[0], 5: T[1] * L[0]}),
         ("C", "CH3", 4, "CH3", {k: T[0] * T[1] for k in (2, 3, 5, 6)}))


def words(f):
    if f < 1:
        return f"{f:.2f}"
    if f < 1000:
        return f"{f:.0f}"
    if f < 10000:
        return f"{f:.0f}"
    n = 3 - len(f"{f:.0f}")
    return f"{round(f, n):,.0f}".replace(",", r"\\,")


@figure("o2-10-answer-three-guests", size=(FULL, H), aspect="auto", kind="structure",
        alt="The same three rings with a number at each free place. A: 48 000 between the two CH3 groups, 98 600 at the two places beside one and opposite the other, 37 at the last place. B: 0.22 beside CH3 and 0.21 beside Cl. C: 1336 at all four places. The deeper the green, the larger the factor; brown is less than 1.")
def answer(c):
    page(c, FULL, H)
    for i, (letter, one, where, two, factors) in enumerate(RINGS):
        x = 2.25 + 4.5 * i
        r = Ring(c, x, 3.2, 0.72)
        r.guest(1, one)
        r.guest(where, two, far=1.0 if where == 4 else 0.9)
        for k, f in factors.items():
            p = r.out(k, 0.42)
            c.circle(p, 0.18, color="ink", width=0.8, fill=tint(CENTRE, max(0.0, 0.9 - 0.18 * math.log10(f))) if f > 1 else tint(OUT, 0.4))
            left = k in (5, 6)
            if k == 4:
                say(c, p[0], p[1] - 0.42, words(f))
            else:
                say(c, p[0] + (-0.25 if left else 0.25), p[1], words(f), pos="left" if left else "right")
        tag(c, letter, x, 0.4)
