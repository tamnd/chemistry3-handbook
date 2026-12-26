"""B3, Chapter 2, fig:dhm-check-bubble. An invented text of 2000 letters: a long weak row A, a strong row B, a very narrow weak place C and a middling place D."""

import math

from _b3 import DNA, EDGE, note, page
from _b3_01 import plot, words
from chb.figlib import FULL, figure

PLACES = (("A", 520, 95, 1.55), ("B", 1050, 110, -1.3), ("C", 1390, 9, 1.75), ("D", 1700, 60, 0.75))


def mean(n):
    v = -6.4 + 0.16 * math.sin(n / 37) + 0.12 * math.sin(n / 17 + 1) + 0.1 * math.sin(n / 71 + 2)
    return v + sum(high * math.exp(-(((n - m) / wide) ** 4)) for _, m, wide, high in PLACES)


@figure("b3-02-check-first-bubble", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A line along 2000 letters. At A it is low over some 200 letters. At B it is high over a similar length. At C there is a very narrow and very deep notch. At D it is a little low over about 120 letters.")
def first_bubble(c):
    page(c, FULL, 2.8)
    at = plot(c, 1.3, 1.25, 11.8, 4.9, (0, 2000), (-4, -8), [0, 500, 1000, 1500, 2000], [-4, -5, -6, -7, -8], "", "mean worth of a step, kJ/mol", ywords=[f"$-{k}$" for k in (4, 5, 6, 7, 8)])
    c.path([at(4 * k, mean(4 * k)) for k in range(501)], color=DNA, width=1.8)
    for name, m, _, high in PLACES:
        p = at(m, mean(m))
        words(c, p[0], p[1] + (-0.35 if high > 0 else 0.35), name)
    words(c, 13.1, 0.42, "letter", "left")
    c.segment((1.3, 1.25), (13.1, 1.25), color=EDGE, width=1.0)
    note(c, 11.8, 0.42)
